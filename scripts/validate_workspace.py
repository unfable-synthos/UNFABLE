#!/usr/bin/env python3
"""Validate the UNFABLE greenfield repository structure."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_FILES = [
    "README.md",
    "MAINTAINERS.md",
    "AGENTS.md",
    "CONTEXT.md",
    ".codex/skills/unfable-public-maintainer/SKILL.md",
    ".codex/skills/unfable-public-maintainer/agents/openai.yaml",
    ".gitignore",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/public_safe_contribution.yml",
    ".github/ISSUE_TEMPLATE/safety_report.yml",
    ".github/workflows/validate.yml",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "LICENSE",
    "NOTICE",
    "ROADMAP.md",
    "SECURITY.md",
    "pyproject.toml",
    "_config/verification-contract.md",
    "_config/voice-and-conventions.md",
    "docs/product/unfable-product-brief.md",
    "docs/index.md",
    "docs/faq.md",
    "docs/architecture/icm-derived-folder-model.md",
    "docs/whitepaper/unfable-reasoning-commons.md",
    "docs/node/local-validation-node-spec.md",
    "docs/node/contribution-bundle-schema-v0.md",
    "docs/governance/equal-node-governance.md",
    "docs/rfcs/0000-template.md",
    "docs/credits/upstream-attribution.md",
    "docs/openai/current-openai-guidance.md",
    "docs/build-plan/local-git-bootstrap.md",
    "docs/safety/compliance-boundaries.md",
    "docs/safety/redaction-policy-v0.md",
    "docs/launch/quiet-launch-checklist.md",
    "docs/launch/viral-without-leaks.md",
    "docs/launch/hacker-news-draft.md",
    "docs/launch/creator-brief.md",
    "docs/launch/demo-script.md",
    "docs/maintainers/2026-06-14_current-state.md",
    "harness/run_harness.sh",
    "scripts/build_tiny_demo.py",
    "scripts/count_fable_tokens.py",
    "examples/tiny-demo/README.md",
    "tests/fixtures/sanitizer-behavior.md",
]

REQUIRED_STAGE_SECTIONS = ["## Inputs", "## Process", "## Outputs", "## Completion"]
STAGE_RE = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*$")
PUBLIC_TEXT_GLOBS = ("*.md", "*.py", "*.toml", "*.yaml", "*.yml", ".gitignore", "LICENSE")
FORBIDDEN_PUBLIC_PATHS = ("HANDOFF.md", "docs/handoff")
FORBIDDEN_PUBLIC_MARKERS = (
    "/" + "Users" + "/",
    "br" + "ett",
    "Mac" + "Book",
    "Premium" + "Pin",
    "Claude" + "_PP",
)
NO_TIER_PHRASE = "no paid tiers, no VIP unlocks, no early-access hierarchy, and no reputation gate"


def compact_text(text: str) -> str:
    return " ".join(text.split())


def validate_required_files(root: Path) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            errors.append(f"missing required file: {rel}")
    for rel in FORBIDDEN_PUBLIC_PATHS:
        if (root / rel).exists():
            errors.append(f"stale public handoff path should be renamed: {rel}")
    return errors


def validate_stage(stage: Path) -> list[str]:
    errors: list[str] = []
    if not STAGE_RE.fullmatch(stage.name):
        errors.append(f"stage name is not NN-slug format: {stage.name}")

    context = stage / "CONTEXT.md"
    if not context.is_file():
        errors.append(f"{stage.name}: missing CONTEXT.md")
        return errors

    text = context.read_text(encoding="utf-8")
    for section in REQUIRED_STAGE_SECTIONS:
        if section not in text:
            errors.append(f"{stage.name}: missing section {section}")

    line_count = len(text.splitlines())
    if line_count > 80:
        errors.append(f"{stage.name}: CONTEXT.md has {line_count} lines; max is 80")

    for child in ("references", "output"):
        if not (stage / child).is_dir():
            errors.append(f"{stage.name}: missing {child}/")

    return errors


def validate_stages(root: Path) -> list[str]:
    stages_dir = root / "stages"
    if not stages_dir.is_dir():
        return ["missing stages/ directory"]

    stages = sorted(path for path in stages_dir.iterdir() if path.is_dir())
    if not stages:
        return ["no stages found"]

    errors: list[str] = []
    numbers: list[int] = []
    for stage in stages:
        errors.extend(validate_stage(stage))
        try:
            numbers.append(int(stage.name.split("-", 1)[0]))
        except ValueError:
            errors.append(f"stage has nonnumeric prefix: {stage.name}")

    expected = list(range(1, len(numbers) + 1))
    if numbers != expected:
        errors.append(f"stage prefixes are {numbers}, expected {expected}")

    return errors


def validate_docs(root: Path) -> list[str]:
    errors: list[str] = []
    openai_doc = root / "docs/openai/current-openai-guidance.md"
    product_doc = root / "docs/product/unfable-product-brief.md"
    docs_index_doc = root / "docs/index.md"
    faq_doc = root / "docs/faq.md"
    safety_doc = root / "docs/safety/compliance-boundaries.md"
    redaction_policy_doc = root / "docs/safety/redaction-policy-v0.md"
    whitepaper_doc = root / "docs/whitepaper/unfable-reasoning-commons.md"
    node_doc = root / "docs/node/local-validation-node-spec.md"
    bundle_schema_doc = root / "docs/node/contribution-bundle-schema-v0.md"
    governance_doc = root / "docs/governance/equal-node-governance.md"
    rfc_template_doc = root / "docs/rfcs/0000-template.md"
    license_doc = root / "LICENSE"
    notice_doc = root / "NOTICE"
    attribution_doc = root / "docs/credits/upstream-attribution.md"
    readme_doc = root / "README.md"
    code_of_conduct_doc = root / "CODE_OF_CONDUCT.md"
    contributing_doc = root / "CONTRIBUTING.md"
    governance_root_doc = root / "GOVERNANCE.md"
    security_root_doc = root / "SECURITY.md"
    roadmap_doc = root / "ROADMAP.md"
    launch_doc = root / "docs/launch/viral-without-leaks.md"
    launch_checklist_doc = root / "docs/launch/quiet-launch-checklist.md"
    demo_script_doc = root / "docs/launch/demo-script.md"
    tiny_demo_example_doc = root / "examples/tiny-demo/README.md"
    maintainers_doc = root / "MAINTAINERS.md"
    detailed_maintainer_doc = root / "docs/maintainers/2026-06-14_current-state.md"
    public_maintainer_skill = root / ".codex/skills/unfable-public-maintainer/SKILL.md"

    openai_text = openai_doc.read_text(encoding="utf-8") if openai_doc.is_file() else ""
    for required in (
        "developers.openai.com/codex/guides/agents-md",
        "developers.openai.com/api/docs/guides/latest-model",
        "developers.openai.com/api/docs/guides/migrate-to-responses",
    ):
        if required not in openai_text:
            errors.append(f"OpenAI guidance missing source URL: {required}")

    product_text = product_doc.read_text(encoding="utf-8") if product_doc.is_file() else ""
    if "not a model clone" not in product_text:
        errors.append("product brief must preserve the non-clone boundary")
    if "point any model at the harness" not in product_text.lower():
        errors.append("product brief must preserve model-agnostic harness language")

    docs_index_text = docs_index_doc.read_text(encoding="utf-8") if docs_index_doc.is_file() else ""
    for required in (
        "Whitepaper",
        "FAQ",
        "Contribution bundle schema v0",
        "Redaction policy v0",
        "RFC template",
        "Code of conduct",
    ):
        if required not in docs_index_text:
            errors.append(f"docs index missing navigation item: {required}")

    faq_text = faq_doc.read_text(encoding="utf-8") if faq_doc.is_file() else ""
    for required in (
        "Does UNFABLE upload my logs?",
        "No. UNFABLE has no paid tiers",
        "transparency without leaks",
        "not a model clone",
    ):
        if required not in compact_text(faq_text):
            errors.append(f"FAQ missing public answer: {required}")

    safety_text = safety_doc.read_text(encoding="utf-8") if safety_doc.is_file() else ""
    if "Not Allowed" not in safety_text:
        errors.append("safety doc must include Not Allowed section")
    if NO_TIER_PHRASE not in compact_text(safety_text):
        errors.append("safety doc must include the no-tier principle")

    redaction_policy_text = (
        redaction_policy_doc.read_text(encoding="utf-8")
        if redaction_policy_doc.is_file()
        else ""
    )
    redaction_policy_compact = compact_text(redaction_policy_text)
    for required in (
        "Uploading is never automatic in v0",
        "raw prompts",
        "hostnames",
        "private project names",
        "fail closed",
    ):
        if required not in redaction_policy_compact:
            errors.append(f"redaction policy missing required rule: {required}")

    whitepaper_text = (
        whitepaper_doc.read_text(encoding="utf-8") if whitepaper_doc.is_file() else ""
    )
    if "MIT license" not in whitepaper_text:
        errors.append("whitepaper must state the MIT license")
    if NO_TIER_PHRASE not in compact_text(whitepaper_text):
        errors.append("whitepaper must include the no-tier principle")
    if "automatic upload" not in whitepaper_text:
        errors.append("whitepaper must state there is no automatic upload")
    for required in ("The Hook For Contributors", "What Counts As Quality", "Contributor Call"):
        if required not in whitepaper_text:
            errors.append(f"whitepaper missing public-facing section: {required}")

    node_text = node_doc.read_text(encoding="utf-8") if node_doc.is_file() else ""
    for required in (
        "Runs locally only",
        "Never uploads automatically",
        "hostnames, usernames, absolute paths",
    ):
        if required not in node_text:
            errors.append(f"node spec missing required privacy language: {required}")

    bundle_schema_text = (
        bundle_schema_doc.read_text(encoding="utf-8") if bundle_schema_doc.is_file() else ""
    )
    for required in (
        "unfable.contribution_bundle.v0",
        "automatic_upload",
        "machine_derived",
        "Forbidden Public Fields",
        "Synthetic Example",
    ):
        if required not in bundle_schema_text:
            errors.append(f"bundle schema missing required section: {required}")

    governance_text = (
        governance_doc.read_text(encoding="utf-8") if governance_doc.is_file() else ""
    )
    if "Everyone who runs a valid node has equal say" not in compact_text(governance_text):
        errors.append("governance doc must preserve equal node say")
    if "No governance token" not in governance_text:
        errors.append("governance doc must reject governance-token framing")

    rfc_template_text = (
        rfc_template_doc.read_text(encoding="utf-8") if rfc_template_doc.is_file() else ""
    )
    for required in (
        "Public-Safe Data Impact",
        "Governance Impact",
        "Test Plan",
        "Open Questions",
    ):
        if required not in rfc_template_text:
            errors.append(f"RFC template missing required section: {required}")

    license_text = license_doc.read_text(encoding="utf-8") if license_doc.is_file() else ""
    if "MIT License" not in license_text:
        errors.append("LICENSE must be MIT")

    notice_text = notice_doc.read_text(encoding="utf-8") if notice_doc.is_file() else ""
    if "Bitcoin Core" not in notice_text or "MIT License" not in notice_text:
        errors.append("NOTICE must credit Bitcoin Core and its MIT license")
    if "ICM / Fable Engine reference" not in notice_text:
        errors.append("NOTICE must credit the ICM / Fable Engine reference")
    for required in ("TRIBE v2", "CC BY-NC 4.0", "MiroFish", "AGPL-3.0"):
        if required not in notice_text:
            errors.append(f"NOTICE missing upstream/license credit: {required}")

    attribution_text = (
        attribution_doc.read_text(encoding="utf-8") if attribution_doc.is_file() else ""
    )
    for required in (
        "https://github.com/bitcoin/bitcoin",
        "debac5f2cd16b5e457888c63eec0e3c0bb86330c",
        "https://github.com/facebookresearch/tribev2",
        "38b3db073a7fa5bfbfc7fdd894b1a3536e4553e3",
        "https://github.com/666ghj/MiroFish",
        "96096ea0ff42b1a30cbc41a1560b8c91090f9968",
        "folder-as-program",
    ):
        if required not in attribution_text:
            errors.append(f"attribution doc missing required credit: {required}")
    for required in ("CC BY-NC 4.0", "AGPL-3.0", "does not vendor"):
        if required not in attribution_text:
            errors.append(f"attribution doc missing license boundary: {required}")

    launch_text = launch_doc.read_text(encoding="utf-8") if launch_doc.is_file() else ""
    for required in (
        "transparency without leaks",
        "Do not chase growth",
        "leaked prompts",
        "private transcripts",
        "model cloning",
    ):
        if required not in launch_text:
            errors.append(f"launch doc missing safe-growth boundary: {required}")

    launch_checklist_text = (
        launch_checklist_doc.read_text(encoding="utf-8")
        if launch_checklist_doc.is_file()
        else ""
    )
    for required in (
        "Hard Red Lines",
        "leaked system prompts",
        "raw private transcripts",
        "API keys or secrets",
        "jailbreak or policy-bypass material",
    ):
        if required not in launch_checklist_text:
            errors.append(f"launch checklist missing red-line item: {required}")

    readme_text = readme_doc.read_text(encoding="utf-8") if readme_doc.is_file() else ""
    for required in (
        "Why Contribute",
        "What To Do First",
        "CONTRIBUTING.md",
        "MAINTAINERS.md",
        "docs/index.md",
        "docs/faq.md",
        "docs/node/contribution-bundle-schema-v0.md",
        "docs/safety/redaction-policy-v0.md",
    ):
        if required not in readme_text:
            errors.append(f"README missing public-facing repo hook: {required}")

    code_of_conduct_text = (
        code_of_conduct_doc.read_text(encoding="utf-8")
        if code_of_conduct_doc.is_file()
        else ""
    )
    for required in (
        "transparency without leaks",
        "Doxxing",
        "pseudonymous contributors",
        "leaked prompts",
    ):
        if required not in code_of_conduct_text:
            errors.append(f"CODE_OF_CONDUCT missing required boundary: {required}")

    contributing_text = (
        contributing_doc.read_text(encoding="utf-8") if contributing_doc.is_file() else ""
    )
    for required in ("The Hook", "Public-Safe Bundle Rule", "No paid tiers"):
        if required not in contributing_text:
            errors.append(f"CONTRIBUTING missing required contributor language: {required}")

    root_governance_text = (
        governance_root_doc.read_text(encoding="utf-8") if governance_root_doc.is_file() else ""
    )
    if "Everyone who runs a valid node has equal say" not in compact_text(root_governance_text):
        errors.append("root GOVERNANCE must preserve equal node say")

    security_text = (
        security_root_doc.read_text(encoding="utf-8") if security_root_doc.is_file() else ""
    )
    if "Do not paste" not in security_text or "synthetic examples" not in security_text:
        errors.append("SECURITY must warn against posting private data")

    roadmap_text = roadmap_doc.read_text(encoding="utf-8") if roadmap_doc.is_file() else ""
    if "Non-Roadmap" not in roadmap_text or "Model cloning" not in roadmap_text:
        errors.append("ROADMAP must include non-roadmap safety boundaries")

    maintainers_text = (
        maintainers_doc.read_text(encoding="utf-8") if maintainers_doc.is_file() else ""
    )
    for required in (
        "UNFABLE Contributors <contributors@unfable.invalid>",
        "transparency without leaks",
        "Do not publish",
        "scripts/build_tiny_demo.py",
    ):
        if required not in maintainers_text:
            errors.append(f"MAINTAINERS missing resume/safety language: {required}")

    detailed_maintainer_text = (
        detailed_maintainer_doc.read_text(encoding="utf-8")
        if detailed_maintainer_doc.is_file()
        else ""
    )
    for required in (
        "Public Identity",
        "Tiny Demo",
        "Legal And Safety Boundary",
        "Do not push from a personal GitHub account",
    ):
        if required not in detailed_maintainer_text:
            errors.append(f"detailed maintainer notes missing required section: {required}")

    public_maintainer_skill_text = (
        public_maintainer_skill.read_text(encoding="utf-8")
        if public_maintainer_skill.is_file()
        else ""
    )
    public_maintainer_skill_compact = compact_text(public_maintainer_skill_text)
    for required in (
        "transparency without leaks",
        "no paid tiers, no VIP unlocks, no early-access hierarchy, and no reputation gate",
        "MAINTAINERS.md",
        "Do not push with a personal GitHub actor",
    ):
        if required not in public_maintainer_skill_compact:
            errors.append(f"public maintainer skill missing required guardrail: {required}")

    demo_script_text = (
        demo_script_doc.read_text(encoding="utf-8") if demo_script_doc.is_file() else ""
    )
    for required in (
        "scripts/build_tiny_demo.py",
        "public-safe",
        "automatic_upload: false",
        "Do not show or create raw transcript files",
    ):
        if required not in demo_script_text:
            errors.append(f"demo script doc missing tiny-demo language: {required}")

    tiny_demo_example_text = (
        tiny_demo_example_doc.read_text(encoding="utf-8")
        if tiny_demo_example_doc.is_file()
        else ""
    )
    for required in (
        "privacy_mode: public_safe",
        "automatic_upload: false",
        "What It Proves",
        "What It Does Not Prove",
        "Expected result: no matches",
    ):
        if required not in tiny_demo_example_text:
            errors.append(f"tiny demo example missing required language: {required}")

    return errors


def validate_public_text(root: Path) -> list[str]:
    errors: list[str] = []
    paths: set[Path] = set()
    for pattern in PUBLIC_TEXT_GLOBS:
        paths.update(root.rglob(pattern))

    for path in sorted(paths):
        if ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(root)
        lowered = text.lower()
        for marker in FORBIDDEN_PUBLIC_MARKERS:
            if marker.lower() in lowered:
                errors.append(f"public text contains local/private marker {marker!r}: {rel}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".", help="repo root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors: list[str] = []
    errors.extend(validate_required_files(root))
    errors.extend(validate_stages(root))
    errors.extend(validate_docs(root))
    errors.extend(validate_public_text(root))

    if errors:
        print("UNFABLE workspace validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("OK UNFABLE workspace validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
