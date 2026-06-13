# AGENTS.md - UNFABLE

You are in the UNFABLE greenfield repo.

## Mission

Build UNFABLE as a public, always-free reasoning commons. Users run local
validation nodes, review public-safe contribution bundles, and improve a shared
reasoning harness without exposing private data. Keep the project legally clean:
do not clone, extract, impersonate, or reverse engineer private model behavior
or proprietary systems.

## Source Boundaries

- External reference folders are read-only unless the user explicitly says
  otherwise.
- This repository is the writable UNFABLE workspace.
- Keep the original Pages handoff local; convert durable product facts into
  markdown under `docs/`.
- Do not push, publish, or create a remote unless the user explicitly asks.
- Public docs and contribution outputs must not include personal names,
  machine-specific paths, hostnames, raw transcripts, secrets, or private project
  names.

## Workflow

- Read `CONTEXT.md` first, then the stage `CONTEXT.md` matching the task.
- Keep stable rules in `_config/`, `docs/`, or `stages/*/references/`.
- Keep mutable per-run output in `stages/*/output/`.
- Use deterministic scripts for mechanical checks.
- Use prompt work only where judgment, interpretation, or synthesis is needed.

## Verification

Before claiming repo work is done, run:

```bash
bash harness/run_harness.sh
```

Report the command and whether it passed. If it fails, fix the root cause or
return the exact blocker.

## Build Conventions

- Plain markdown for contracts and handoffs.
- Python scripts use only the standard library unless a dependency is justified.
- Prefer small, reviewable files over large instruction blobs.
- Prompts and schemas belong in versioned code/docs with fixtures and evals.
- Root `AGENTS.md` should stay compact; put deeper details in routed docs.
- No paid tiers, VIP unlocks, early-access hierarchy, or reputation gate.
