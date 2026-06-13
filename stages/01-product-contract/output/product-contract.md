# UNFABLE Product Contract

Status: approved for Stage 02 by user prompt "proceed"
Created: 2026-06-13
Stage: `01-product-contract`

## Product Promise

UNFABLE is an MIT-licensed, public, always-free reasoning commons. It gives
builders a local validation node and a transparent filesystem harness where AI
work is organized through clear context, numbered stages, durable handoffs,
explicit review gates, and repeatable evaluation. It helps any model produce
better outcomes when pointed at the harness, not by imitating, extracting, or
cloning any model.

## Primary User

The first user is a technical builder or early node runner who uses AI agents
heavily and wants their work to become less ephemeral. They need a repo-shaped
system that can preserve intent, context, intermediate decisions, checks, and
outputs across sessions, agents, and future collaborators while keeping private
logs local unless a public-safe bundle is explicitly contributed.

## Problem

AI-assisted work often disappears into chat history or gets mixed into an
unreviewable sprawl of prompts, notes, screenshots, and partial code. This makes
it hard to know:

- what the agent was supposed to do
- what sources it used
- what was actually produced
- what was verified
- where a mistake entered the workflow
- what a future agent should do next

UNFABLE turns that into a local, inspectable project structure and a commons loop
for voluntary, sanitized contribution.

## Workflow Contract

The first UNFABLE workflow is sequential and review-gated:

1. Capture the product contract.
2. Map the architecture.
3. Scaffold the repo and scripts.
4. Design runtime/API behavior.
5. Build evaluation fixtures and checks.
6. Prepare local ship readiness.

Every stage reads stable references, writes a durable output, and hands that
output to the next stage. Human review sits between stages.

The public commons loop is:

1. Run a local UNFABLE node.
2. Validate and sanitize on your own hardware.
3. Review the public-safe contribution bundle.
4. Contribute voluntarily.
5. Everyone benefits as the harness improves.

## Goals

- Provide a small, understandable folder contract for AI projects.
- Preserve reasoning-relevant context in markdown files instead of hidden chat.
- Support Codex, GPT-5.5, Claude, and other agents through normal instruction
  surfaces.
- Keep prompts, rubrics, schemas, and fixtures versioned in Git.
- Make checks deterministic wherever possible.
- Keep safety and provenance visible from the first commit.
- Encourage opt-in pattern sharing without bundling private user data.
- Give everyone who runs a valid node equal provisional say in the commons.
- Stay model-agnostic: point any model at the harness.

## Non-Goals

UNFABLE will not:

- clone, impersonate, or extract a proprietary model
- jailbreak systems or bypass provider rules
- collect private data without authorization
- store secrets or raw private exports in Git by default
- hide implementation state in non-diffable artifacts
- replace application frameworks where real-time concurrency or production
  multi-user state isolation is required
- sell tokens, paid tiers, VIP unlocks, or privileged early access
- claim production-grade Sybil resistance in v0

## Inputs And Data Boundary

Allowed inputs are user-owned or opt-in materials:

- local project files
- markdown contracts
- explicitly provided handoff docs
- user-approved transcript summaries
- evaluation fixtures created for the project

Raw rich documents, local transcripts, API keys, secrets, and private exports are
not committed unless explicitly approved and safe to publish.

Public contribution bundles must not include hostnames, usernames, absolute
paths, machine IDs, raw transcripts, API keys, or private project names.

## No-Tier Principle

UNFABLE has no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate. Everyone who runs a valid node has equal say. The advantage is
that every model pointed at the harness gets better structure and better
outcomes.

## First Done Condition

The greenfield repo is sane when this command exits 0:

```bash
bash harness/run_harness.sh
```

The first product-level output is accepted when this file is reviewed and can be
used as the input to `stages/02-architecture-map/`.

## Open Questions

These do not block the repo scaffold, but they do block runtime implementation:

- What is the minimum local node bundle format that proves public-safe
  contribution?
- What is the first evaluation fixture set that shows better outcomes when any
  model is pointed at the harness?
- Which aggregate artifacts are safe and useful to publish in the first GitHub
  push?
- When does the token scanner graduate from local proof to contribution-node
  component?

## Review Decision

Human reviewer chooses one:

- Approved for Stage 02 architecture map.
- Revise product scope before Stage 02.
- Split into a smaller first milestone before Stage 02.
