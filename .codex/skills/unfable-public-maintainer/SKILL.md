---
name: unfable-public-maintainer
description: Keep UNFABLE public-safe, neutral, and contributor-ready. Use when Codex edits UNFABLE docs, launch copy, governance language, README/public repo surfaces, maintainer notes, contribution bundles, validation scripts, commits, release prep, or any work that could expose personal identity, local machine details, secrets, private project names, raw transcripts, leaked prompts, tier/VIP framing, or legal/safety risk.
---

# UNFABLE Public Maintainer

## Overview

Apply UNFABLE's public reasoning-commons rules before editing, committing, or
preparing release-facing material. Preserve the public story: transparency
without leaks.

## Workflow

1. Confirm the work is for public UNFABLE, not a private project or personal
   founder identity.
2. Prefer expert public labels: `MAINTAINERS.md`, `docs/maintainers/`,
   `SECURITY.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`, `NOTICE`, `ROADMAP.md`.
   Avoid public repo labels that read like private session notes.
3. Preserve the commons model:
   - MIT licensed
   - always free
   - no paid tiers, no VIP unlocks, no early-access hierarchy, and no reputation gate
   - everyone who runs a valid node has equal say
   - point any model at the harness
4. Preserve the safety boundary:
   - no raw private transcripts
   - no leaked system prompts or hidden provider instructions
   - no model-cloning claims
   - no jailbreak or policy-bypass material
   - no token sale, governance token, or speculative financial framing
5. Keep local-node behavior explicit:
   - runs locally only
   - sanitizes on user hardware
   - produces a public-safe contribution bundle
   - never uploads automatically
   - excludes hostnames, usernames, absolute paths, machine IDs, raw transcripts,
     API keys, and private project names
6. Before committing, run the harness and focused privacy scans.

## Public Copy Rules

Use language that makes UNFABLE credible to careful contributors:

- Say "public-safe contribution bundles" instead of "donated tokens" or raw logs.
- Say "maintainer notes" instead of private session-note labels for public repo artifacts.
- Say "reasoning commons" and "local validation node" instead of private harness
  language.
- Keep the hook sharp: better shared structure makes the harness better for
  every model people already use.
- Make claims as v0/provisional when governance or sanitization is not
  production-grade yet.

## Commit Hygiene

Use neutral commit metadata already configured in the repo. Do not push with a
personal GitHub actor. Keep commit messages professional and artifact-oriented,
for example:

- `Add maintainer runbook and current-state notes`
- `Rename public notes to maintainer notes`
- `Tighten public-safe launch guardrails`
- `Add local validation node fixture`

Do not commit `.env`, screenshots, browser exports, generated private
diagnostics, local bundle output, or any file that contains personal identity
markers.

## Verification

Run these before presenting public-ready work:

```bash
bash harness/run_harness.sh
python3 -m py_compile scripts/build_tiny_demo.py scripts/validate_workspace.py scripts/count_fable_tokens.py
git ls-files -z --cached --exclude-standard | xargs -0 rg -n -I "Bearer [A-Za-z0-9._-]{20,}|sk-[A-Za-z0-9_-]{20,}|BEGIN [A-Z ]*PRIVATE KEY|github_(pat|oauth)_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9_]{20,}"
```

Expected secret scans should return no matches. Also run a private local marker
scan for the current user's name, email, account names, hostnames, absolute home
paths, and private project aliases without committing that marker list. If any
scan returns matches, stop and fix or explain the exact public-safe reason the
match is acceptable.

## Launch Guardrail

Make UNFABLE viral by being the trustworthy alternative. The line is bright:
show synthetic demos, local validation, redaction reports, public-safe bundles,
and model-agnostic harness value. Do not use leaks as growth fuel.
