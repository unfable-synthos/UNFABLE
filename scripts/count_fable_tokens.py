#!/usr/bin/env python3
"""Count local Fable token usage from Claude Code JSONL transcripts.

This script is read-only against the transcript source. It deduplicates streamed
usage snapshots by message id and keeps the largest/final output token count for
each billed model call.

Default outputs are public-safe: local paths, project names, session names, and
message ids are redacted or anonymized. Use --private-detail only for local
diagnostics that will not be contributed or published.
"""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import secrets
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


EDT = timezone(timedelta(hours=-4))


@dataclass
class Usage:
    input_tokens: int
    output_tokens: int
    cache_creation_tokens: int
    cache_read_tokens: int
    timestamp: str | None
    project: str
    session: str
    model: str


def safe_int(value: Any) -> int:
    if value is None:
        return 0
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def iter_jsonl(path: Path):
    try:
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                yield line
    except OSError:
        return


def project_name(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).parts[0]
    except (ValueError, IndexError):
        return "unknown"


def public_key(prefix: str, value: str, salt: str) -> str:
    digest = hashlib.sha256(f"{salt}:{prefix}:{value}".encode("utf-8")).hexdigest()
    return f"{prefix}_{digest[:16]}"


def local_day(timestamp: str | None) -> tuple[str, str | None]:
    if not timestamp:
        return "unknown", None
    try:
        dt = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(EDT)
    except ValueError:
        return "unknown", None
    return dt.strftime("%Y-%m-%d"), dt.isoformat()


def scan(
    root: Path,
    model_substring: str,
    *,
    private_detail: bool,
    salt: str,
) -> tuple[dict[str, Any], list[list[Any]]]:
    files = sorted(root.glob("**/*.jsonl"))
    model_substring = model_substring.lower()
    by_message: dict[str, Usage] = {}
    files_scanned = 0
    lines_scanned = 0

    for path in files:
        files_scanned += 1
        project = project_name(root, path)
        session = path.stem
        for line in iter_jsonl(path):
            lines_scanned += 1
            lowered = line.lower()
            if '"model"' not in line or model_substring not in lowered:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue

            message = obj.get("message") or {}
            model = str(message.get("model") or obj.get("model") or "")
            if model_substring not in model.lower():
                continue

            usage = message.get("usage") or {}
            if not usage:
                continue

            message_id = message.get("id") or obj.get("requestId") or obj.get("uuid")
            if not message_id:
                continue

            current = Usage(
                input_tokens=safe_int(usage.get("input_tokens")),
                output_tokens=safe_int(usage.get("output_tokens")),
                cache_creation_tokens=safe_int(usage.get("cache_creation_input_tokens")),
                cache_read_tokens=safe_int(usage.get("cache_read_input_tokens")),
                timestamp=obj.get("timestamp"),
                project=project,
                session=session,
                model=model,
            )

            previous = by_message.get(str(message_id))
            if previous is None:
                by_message[str(message_id)] = current
                continue

            previous.input_tokens = max(previous.input_tokens, current.input_tokens)
            previous.cache_creation_tokens = max(
                previous.cache_creation_tokens,
                current.cache_creation_tokens,
            )
            previous.cache_read_tokens = max(
                previous.cache_read_tokens,
                current.cache_read_tokens,
            )
            if current.output_tokens >= previous.output_tokens:
                previous.output_tokens = current.output_tokens
                previous.timestamp = current.timestamp
                previous.project = current.project
                previous.session = current.session
                previous.model = current.model

    totals = collections.Counter()
    per_day: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    per_project: dict[str, collections.Counter[str]] = collections.defaultdict(
        collections.Counter
    )
    rows: list[list[Any]] = []

    for message_id, usage in by_message.items():
        totals["uncached_input_tokens"] += usage.input_tokens
        totals["output_tokens"] += usage.output_tokens
        totals["cache_creation_tokens"] += usage.cache_creation_tokens
        totals["cache_read_tokens"] += usage.cache_read_tokens

        day, local_timestamp = local_day(usage.timestamp)
        project_label = (
            usage.project
            if private_detail
            else public_key("project", usage.project, salt)
        )
        session_label = (
            usage.session
            if private_detail
            else public_key("session", usage.session, salt)
        )
        message_label = (
            message_id
            if private_detail
            else public_key("message", message_id, salt)
        )

        for counter in (per_day[day], per_project[project_label]):
            counter["uncached_input_tokens"] += usage.input_tokens
            counter["output_tokens"] += usage.output_tokens
            counter["cache_creation_tokens"] += usage.cache_creation_tokens
            counter["cache_read_tokens"] += usage.cache_read_tokens
            counter["messages"] += 1

        if private_detail:
            rows.append(
                [
                    message_label,
                    usage.model,
                    usage.timestamp,
                    local_timestamp,
                    project_label,
                    session_label,
                    usage.input_tokens,
                    usage.output_tokens,
                    usage.cache_creation_tokens,
                    usage.cache_read_tokens,
                ]
            )
        else:
            rows.append(
                [
                    message_label,
                    usage.model,
                    day,
                    project_label,
                    session_label,
                    usage.input_tokens,
                    usage.output_tokens,
                    usage.cache_creation_tokens,
                    usage.cache_read_tokens,
                ]
            )

    total_input = (
        totals["uncached_input_tokens"]
        + totals["cache_creation_tokens"]
        + totals["cache_read_tokens"]
    )
    summary = {
        "source_root": str(root) if private_detail else "local-transcript-root",
        "model_substring": model_substring,
        "privacy_mode": "private_diagnostic" if private_detail else "public_safe",
        "files_scanned": files_scanned,
        "lines_scanned": lines_scanned,
        "distinct_billed_messages": len(by_message),
        "uncached_input_tokens": totals["uncached_input_tokens"],
        "output_tokens": totals["output_tokens"],
        "cache_creation_tokens": totals["cache_creation_tokens"],
        "cache_read_tokens": totals["cache_read_tokens"],
        "total_input_tokens": total_input,
        "grand_total_tokens": total_input + totals["output_tokens"],
        "per_day": {key: dict(value) for key, value in sorted(per_day.items())},
        "per_project": {
            key: dict(value)
            for key, value in sorted(
                per_project.items(),
                key=lambda item: (-item[1]["messages"], item[0]),
            )
        },
        "redaction_report": {
            "source_root": "kept" if private_detail else "redacted",
            "message_ids": "kept" if private_detail else "salted_hash",
            "project_names": "kept" if private_detail else "salted_hash",
            "session_names": "kept" if private_detail else "salted_hash",
            "timestamps": "full" if private_detail else "day_only",
            "raw_transcripts_included": False,
            "automatic_upload": False,
        },
    }

    rows.sort(key=lambda row: (row[2] or "", row[0]))
    return summary, rows


def write_outputs(
    output_dir: Path,
    summary: dict[str, Any],
    rows: list[list[Any]],
    *,
    private_detail: bool,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "fable_token_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    with (output_dir / "fable_tokens_by_message.csv").open(
        "w",
        encoding="utf-8",
        newline="",
    ) as handle:
        writer = csv.writer(handle)
        if private_detail:
            writer.writerow(
                [
                    "message_id",
                    "model",
                    "timestamp_utc",
                    "timestamp_edt",
                    "project_dir",
                    "session_file",
                    "input_tokens",
                    "output_tokens",
                    "cache_creation_tokens",
                    "cache_read_tokens",
                ]
            )
        else:
            writer.writerow(
                [
                    "message_key",
                    "model",
                    "day_edt",
                    "project_key",
                    "session_key",
                    "input_tokens",
                    "output_tokens",
                    "cache_creation_tokens",
                    "cache_read_tokens",
                ]
            )
        writer.writerows(rows)


def print_summary(summary: dict[str, Any], output_dir: Path | None) -> None:
    print(f"files_scanned: {summary['files_scanned']}")
    print(f"lines_scanned: {summary['lines_scanned']}")
    print(f"distinct_billed_messages: {summary['distinct_billed_messages']:,}")
    print(f"privacy_mode: {summary['privacy_mode']}")
    print("tokens:")
    print(f"  uncached_input: {summary['uncached_input_tokens']:,}")
    print(f"  output: {summary['output_tokens']:,}")
    print(f"  cache_creation: {summary['cache_creation_tokens']:,}")
    print(f"  cache_read: {summary['cache_read_tokens']:,}")
    print(f"  total_input: {summary['total_input_tokens']:,}")
    print(f"  grand_total: {summary['grand_total_tokens']:,}")
    if output_dir:
        print(f"wrote: {output_dir}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        default=str(Path.home() / ".claude" / "projects"),
        help="Claude Code projects transcript root",
    )
    parser.add_argument(
        "--model-substring",
        default="fable",
        help="case-insensitive substring required in model id",
    )
    parser.add_argument(
        "--output-dir",
        help="optional directory for summary JSON and per-message CSV",
    )
    parser.add_argument(
        "--private-detail",
        action="store_true",
        help="include exact local paths/session names for private diagnostics only",
    )
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: transcript root not found: {root}", file=sys.stderr)
        return 1

    salt = secrets.token_hex(16)
    summary, rows = scan(
        root,
        args.model_substring,
        private_detail=args.private_detail,
        salt=salt,
    )
    output_dir = Path(args.output_dir).expanduser().resolve() if args.output_dir else None
    if output_dir:
        write_outputs(
            output_dir,
            summary,
            rows,
            private_detail=args.private_detail,
        )
    print_summary(summary, output_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
