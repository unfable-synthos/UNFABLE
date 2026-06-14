# UNFABLE Product Brief

Source note: this brief is based on the first-page preview of a local technical
source draft created on 2026-06-13. The original Pages bundle remains local and
is ignored by Git by default.

## Origin

The source draft describes UNFABLE as a legally compliant technical
specification that preserves the useful spirit of a creative brainstorm while
omitting unsafe or policy-violating content.

## Core Mission

Create UNFABLE, an MIT-licensed, public, always-free reasoning commons. Users run
a local validation node, sanitize and review their own contribution bundles, and
voluntarily share reasoning patterns that improve a community-owned harness.

## Product Definition

UNFABLE is a filesystem-based reasoning layer and contribution protocol. It gives
users a structured project folder with:

- context documents
- numbered stages
- agent instructions
- evaluation tools
- human review gates
- reproducible review packets
- local validation and sanitization before contribution
- equal provisional governance for everyone who runs a valid node
- model-agnostic usage: point any model at the harness

The commons loop is:

1. Run a local UNFABLE node.
2. Validate and sanitize on your own hardware.
3. Review the public-safe contribution bundle.
4. Contribute voluntarily.
5. Everyone benefits as the harness improves.

## Non-Goals

UNFABLE is not a model clone. It is also not:

- a model
- a jailbreak tool
- a secret extraction tool
- an unauthorized data collection system
- a way to reproduce proprietary systems
- a token sale
- a paid-access tier system

## Key Benefits

- Provides a clear context contract for AI models.
- Reduces drift and hallucination by routing work through stage contracts.
- Enforces human-review checkpoints between stages.
- Adds evaluation loops and rubrics for measurable improvement.
- Supports multiple agents such as Codex, GPT-5.5, and Claude through their own
  instruction files.
- Encourages opt-in pattern sharing without bundling private user data.
- Keeps contribution review local-first so users can inspect what leaves their
  machines.

## No-Tier Principle

UNFABLE has no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate. The reward for participation is that the shared harness gets
better for every model pointed at it, including the models used by the people
doing the work.

## First Shipping Shape

The first shippable version should be a local Git repo with:

- a compact `AGENTS.md`
- a root `CONTEXT.md` router
- numbered stage folders
- safety and OpenAI implementation docs
- whitepaper, node, and governance docs
- a machine-checkable harness
- an MIT license
- placeholders for source, fixtures, and tests
