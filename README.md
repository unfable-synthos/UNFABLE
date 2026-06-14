# UNFABLE

<p align="center">
  <img src="assets/brand/unfable-icon-dark-512.png" alt="UNFABLE ring icon" width="240">
</p>

UNFABLE is an MIT-licensed, public, always-free reasoning commons.

The promise is simple: run a node, validate locally, contribute only a
public-safe bundle, and point any model at the harness. The shared structure is
the advantage.

UNFABLE is not a model, not a model clone, and not a system for extracting
private or proprietary behavior. Its job is to organize work for capable AI
agents and help communities improve reasoning workflows in public.

## Why Contribute

You do not contribute to get a paid tier, VIP unlock, badge, or early access.
There are none.

You contribute because the harness you use gets better. Better local validation,
better prompts, better rubrics, better redaction, better examples, better
outcomes from whichever model you already use. Everyone who runs a valid node has
equal say.

## Commons Loop

1. Run a local UNFABLE node.
2. Validate and sanitize on your own hardware.
3. Review the public-safe contribution bundle.
4. Contribute voluntarily.
5. Everyone benefits as the harness improves.

There are no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate. Everyone who runs a valid node has equal say, and participation
improves the shared tool.

## What To Do First

- Read the whitepaper: `docs/whitepaper/unfable-reasoning-commons.md`
- Read the docs index: `docs/index.md`
- Read the FAQ: `docs/faq.md`
- Read maintainer notes: `MAINTAINERS.md`
- Read the node spec: `docs/node/local-validation-node-spec.md`
- Read the bundle schema: `docs/node/contribution-bundle-schema-v0.md`
- Read the redaction policy: `docs/safety/redaction-policy-v0.md`
- Read the contributor guide: `CONTRIBUTING.md`
- Read the launch guardrails: `docs/launch/viral-without-leaks.md`
- Run validation: `bash harness/run_harness.sh`
- Build the tiny demo: `python3 scripts/build_tiny_demo.py`

## Current Status

This repository is in the public bootstrap phase.

- Git repo: public under the neutral UNFABLE owner.
- License: MIT.
- Source shape: inspired by a read-only folder-as-program reference structure.
- Product source: summarized from a local technical source draft and converted
  into markdown docs.
- OpenAI guidance: captured from official OpenAI docs on 2026-06-13.

## Repository Map

```text
AGENTS.md                     Codex operating instructions
CONTEXT.md                    Root router for where to work next
MAINTAINERS.md                Current maintainer runbook and safe operating notes
assets/brand/                 Public UNFABLE ring icon assets
_config/                      Stable project rules
docs/                         Product, whitepaper, node, governance, and safety docs
docs/index.md                 Public docs map
docs/faq.md                   First-reader questions and answers
docs/launch/                  Legal-safe launch kit and outreach drafts
docs/maintainers/             Detailed current-state maintainer notes
docs/rfcs/                    Proposal templates for material changes
examples/tiny-demo/           Tiny synthetic demo explanation
.codex/skills/                Optional Codex skill for public-safe maintainer work
stages/                       Numbered build workflow
scripts/validate_workspace.py Structural validator
scripts/build_tiny_demo.py    Synthetic public-safe bundle demo
harness/run_harness.sh        Machine-checkable done condition
src/unfable/                  Future product source package
tests/                        Future tests and fixtures
NOTICE                         Upstream attribution
CONTRIBUTING.md                How to contribute safely
CODE_OF_CONDUCT.md             Contributor behavior baseline
GOVERNANCE.md                  Equal node governance
SECURITY.md                    Safety and disclosure rules
ROADMAP.md                     Public milestone path
.github/                       Issue, PR, and CI templates
```

## Brand Asset

The primary icon is `assets/brand/unfable-icon-dark-512.png`. Transparent ring
cutouts are also available under `assets/brand/` for layouts that already have a
dark background.

## Verify

```bash
bash harness/run_harness.sh
```

That command is the current repo done condition. It validates required files,
stage structure, and the presence of the local OpenAI/ICM-derived build docs.

## Launch Frame

UNFABLE's public launch frame is transparency without leaks. Do not use leaked
system prompts, hidden provider instructions, raw transcripts, or private logs as
growth fuel. Use the launch kit in `docs/launch/` for safe posts, creator
outreach, and the first local demo.

## Tiny Demo

```bash
python3 scripts/build_tiny_demo.py --output-dir /tmp/unfable_tiny_demo
python3 -m json.tool /tmp/unfable_tiny_demo/contribution_bundle.json
python3 -m json.tool /tmp/unfable_tiny_demo/redaction_report.json
```

The tiny demo uses synthetic private-looking input in memory and writes only
public-safe artifacts. It does not upload anything.

## Local Fable Token Scan

```bash
python3 scripts/count_fable_tokens.py --output-dir /tmp/unfable_fable_tokens
```

This scans local Claude Code transcripts under `~/.claude/projects`, counts
models whose id contains `fable`, and writes public-safe aggregate outputs by
default. Exact project/session details require the explicit `--private-detail`
flag and should not be contributed.

## Next Build Move

Start at `stages/01-product-contract/CONTEXT.md`, write the first product
contract output, then proceed stage by stage. Human review gates sit between
stages.

## Credits

UNFABLE credits Bitcoin Core's public full-node validation model, the read-only
folder-as-program reference used during bootstrap, TRIBE v2, and MiroFish. Code
from non-MIT or license-uncertain sources is not vendored into UNFABLE v0. See
`NOTICE` and `docs/credits/upstream-attribution.md`.
