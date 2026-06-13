#!/usr/bin/env python3
"""Build a tiny public-safe UNFABLE demo bundle from synthetic data.

The demo intentionally creates private-looking synthetic events in memory, then
emits only sanitized aggregate artifacts. It is the smallest safe proof of the
UNFABLE loop: local validation, redaction report, public-safe bundle, no upload.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


SALT = "unfable-demo-v0"


def public_key(prefix: str, value: str) -> str:
    digest = hashlib.sha256(f"{SALT}:{prefix}:{value}".encode("utf-8")).hexdigest()
    return f"{prefix}_{digest[:16]}"


def synthetic_events() -> list[dict[str, Any]]:
    return [
        {
            "message_id": "demo-message-001",
            "timestamp": "2026-06-13T17:20:00-04:00",
            "model": "fable-demo-local",
            "hostname": "example-host",
            "username": "example-user",
            "absolute_path": "/home/example/private-work/alpha/transcript.jsonl",
            "private_project_name": "private-project-alpha",
            "credential_hint": "demo-private-token-alpha",
            "raw_prompt": "Refactor the local node using private project alpha notes.",
            "raw_output": "Implementation plan mentioning private paths and local files.",
            "usage": {
                "input_tokens": 1200,
                "output_tokens": 480,
                "cache_creation_input_tokens": 200,
                "cache_read_input_tokens": 3400,
            },
            "pattern": {
                "intent": "refactor local validation node",
                "shape": "implementation planning with privacy constraints",
                "quality_signal": "converts requirements into scoped file changes",
            },
        },
        {
            "message_id": "demo-message-002",
            "timestamp": "2026-06-13T17:24:00-04:00",
            "model": "fable-demo-local",
            "hostname": "example-host",
            "username": "example-user",
            "absolute_path": "/home/example/private-work/beta/transcript.jsonl",
            "private_project_name": "private-project-beta",
            "credential_hint": "demo-private-token-beta",
            "raw_prompt": "Check whether the bundle leaks local identity fields.",
            "raw_output": "Found private host, user, path, and project markers.",
            "usage": {
                "input_tokens": 900,
                "output_tokens": 360,
                "cache_creation_input_tokens": 100,
                "cache_read_input_tokens": 2100,
            },
            "pattern": {
                "intent": "privacy validation",
                "shape": "negative test with fake local identity markers",
                "quality_signal": "turns leak risk into a repeatable check",
            },
        },
        {
            "message_id": "demo-message-003",
            "timestamp": "2026-06-13T17:31:00-04:00",
            "model": "fable-demo-local",
            "hostname": "example-host",
            "username": "example-user",
            "absolute_path": "/home/example/private-work/gamma/transcript.jsonl",
            "private_project_name": "private-project-gamma",
            "credential_hint": "demo-private-token-gamma",
            "raw_prompt": "Write a public explanation without raw transcript text.",
            "raw_output": "A concise launch explanation with red-line boundaries.",
            "usage": {
                "input_tokens": 760,
                "output_tokens": 410,
                "cache_creation_input_tokens": 80,
                "cache_read_input_tokens": 1800,
            },
            "pattern": {
                "intent": "public explanation",
                "shape": "summarize boundaries and commons loop",
                "quality_signal": "keeps the hook while avoiding leaked prompts",
            },
        },
    ]


def usage_total(event: dict[str, Any]) -> int:
    usage = event["usage"]
    return (
        usage["input_tokens"]
        + usage["output_tokens"]
        + usage["cache_creation_input_tokens"]
        + usage["cache_read_input_tokens"]
    )


def sanitize(events: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    redaction_counts = collections.Counter()
    pattern_counts = collections.Counter()
    model_counts = collections.Counter()
    total_tokens = 0
    pattern_summaries = []

    sensitive_fields = (
        "hostname",
        "username",
        "absolute_path",
        "private_project_name",
        "credential_hint",
        "raw_prompt",
        "raw_output",
    )

    for event in events:
        for field in sensitive_fields:
            if event.get(field):
                redaction_counts[field] += 1

        pattern = event["pattern"]
        pattern_counts[pattern["intent"]] += 1
        model_counts[event["model"]] += 1
        total_tokens += usage_total(event)
        pattern_summaries.append(
            {
                "event_key": public_key("event", event["message_id"]),
                "local_day": event["timestamp"][:10],
                "model_family": "fable-demo",
                "intent": pattern["intent"],
                "prompt_shape": pattern["shape"],
                "quality_signal": pattern["quality_signal"],
                "token_total": usage_total(event),
                "raw_prompt_included": False,
                "raw_output_included": False,
            }
        )

    redaction_report = {
        "schema_version": "unfable.redaction_report.v0",
        "demo_mode": True,
        "source_material": "synthetic in-memory fixture",
        "raw_input_written_to_disk": False,
        "automatic_upload": False,
        "removed_fields": dict(sorted(redaction_counts.items())),
        "removed_categories": {
            "local_identity": ["hostname", "username"],
            "local_filesystem": ["absolute_path"],
            "private_project_context": ["private_project_name"],
            "credential_like_values": ["credential_hint"],
            "raw_transcript_text": ["raw_prompt", "raw_output"],
        },
    }

    bundle = {
        "schema_version": "unfable.contribution_bundle.v0",
        "privacy_mode": "public_safe",
        "demo_mode": True,
        "automatic_upload": False,
        "node_signature": {
            "kind": "demo-pseudonymous",
            "node_key": public_key("node", "tiny-demo"),
            "machine_derived": False,
        },
        "aggregate_metadata": {
            "event_count": len(events),
            "model_families": {"fable-demo": sum(model_counts.values())},
            "task_patterns": dict(sorted(pattern_counts.items())),
            "grand_total_tokens": total_tokens,
        },
        "pattern_summaries": pattern_summaries,
        "safety_assertions": {
            "contains_raw_transcripts": False,
            "contains_hostnames": False,
            "contains_usernames": False,
            "contains_absolute_paths": False,
            "contains_machine_ids": False,
            "contains_api_keys_or_secrets": False,
            "contains_private_project_names": False,
            "contains_hidden_provider_prompts": False,
            "claims_model_cloning": False,
        },
        "redaction_report_file": "redaction_report.json",
    }

    return bundle, redaction_report


def assert_public_safe(bundle: dict[str, Any], redaction_report: dict[str, Any]) -> None:
    serialized = json.dumps(
        {"bundle": bundle, "redaction_report": redaction_report},
        sort_keys=True,
    )
    blocked_values = [
        "example-host",
        "example-user",
        "/home/example",
        "private-project-alpha",
        "private-project-beta",
        "private-project-gamma",
        "demo-private-token-alpha",
        "demo-private-token-beta",
        "demo-private-token-gamma",
        "private paths",
        "private project alpha",
    ]
    matches = [value for value in blocked_values if value in serialized]
    if matches:
        raise ValueError(f"public-safe assertion failed for {len(matches)} marker(s)")


def write_demo(output_dir: Path) -> tuple[Path, Path, Path]:
    events = synthetic_events()
    bundle, redaction_report = sanitize(events)
    assert_public_safe(bundle, redaction_report)

    output_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = output_dir / "contribution_bundle.json"
    report_path = output_dir / "redaction_report.json"
    readme_path = output_dir / "README.txt"

    bundle_path.write_text(json.dumps(bundle, indent=2, sort_keys=True) + "\n")
    report_path.write_text(json.dumps(redaction_report, indent=2, sort_keys=True) + "\n")
    readme_path.write_text(
        "\n".join(
            [
                "UNFABLE tiny demo output",
                "",
                "This directory contains only public-safe synthetic artifacts.",
                "No raw prompt/output text was written.",
                "No upload happened.",
                "",
                "Files:",
                "- contribution_bundle.json",
                "- redaction_report.json",
                "",
            ]
        )
    )

    return bundle_path, report_path, readme_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        default="/tmp/unfable_tiny_demo",
        help="directory for public-safe demo artifacts",
    )
    args = parser.parse_args()

    try:
        bundle_path, report_path, readme_path = write_demo(Path(args.output_dir))
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print("OK tiny demo bundle built")
    print("privacy_mode: public_safe")
    print("automatic_upload: false")
    print(f"bundle: {bundle_path}")
    print(f"redaction_report: {report_path}")
    print(f"readme: {readme_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
