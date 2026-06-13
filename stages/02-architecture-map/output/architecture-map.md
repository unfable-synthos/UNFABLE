# UNFABLE Architecture Map

Status: draft for human review
Created: 2026-06-13
Stage: `02-architecture-map`

## Architecture Decision

UNFABLE v0 starts as an MIT-licensed, agent-agnostic reasoning commons with a
local validation node and filesystem harness, not a hosted app and not a
model-calling runtime. The first shippable shape is a local Git repo that Codex,
Claude, GPT-5.5-backed tools, any other model, or a human can operate through
ordinary files. Direct OpenAI runtime integration is a later stage once the
contracts, fixtures, and checks are stable.

This keeps the first release small, safe, and inspectable.

## System Components

| Component | Path | Layer | Leaf | Purpose |
|---|---|---:|---|---|
| Agent instructions | `AGENTS.md` | L0 | prompt | Compact repo-level operating contract |
| Root router | `CONTEXT.md` | L1 | prompt | Routes user intent to the right stage |
| Stage contracts | `stages/*/CONTEXT.md` | L2 | prompt | Declares inputs, process, outputs, completion |
| Stable docs | `docs/` | L3 | prompt | Product, architecture, safety, OpenAI guidance |
| Project config | `_config/` | L3 | prompt | Verification and convention rules |
| Stage outputs | `stages/*/output/` | L4 | prompt | Durable handoffs between stages |
| Validation harness | `harness/run_harness.sh` | L3/L4 check | script | Repo-wide done condition |
| Structural validator | `scripts/validate_workspace.py` | script | script | Mechanical workspace invariant checks |
| Token scanner | `scripts/count_fable_tokens.py` | script | script | First proof of public-safe local validation |
| Whitepaper | `docs/whitepaper/unfable-reasoning-commons.md` | L3 | prompt | Canonical commons narrative |
| Node spec | `docs/node/local-validation-node-spec.md` | L3 | prompt | Local validation node contract |
| Governance | `docs/governance/equal-node-governance.md` | L3 | prompt | Equal node-key governance framing |
| Future package | `src/unfable/` | code | script | Placeholder for importable runtime/tooling |
| Tests and fixtures | `tests/` | code/data | script | Future deterministic and eval checks |

## Handoff Flow

```text
01-product-contract
  output/product-contract.md
    -> 02-architecture-map
      output/architecture-map.md
        -> 03-repo-scaffold
          output/scaffold-report.md
            -> 04-runtime-design
              output/runtime-design.md
                -> 05-evaluation-harness
                  output/eval-report.md
                    -> 06-ship-readiness
                      output/ship-readiness.md
```

Every stage output is an edit surface. The next stage must treat it as reviewed
input, not hidden state.

## First Milestone Scope

The first milestone is a local project template and harness:

- one repo-level instruction contract
- one root router
- six stage contracts
- safety and provenance docs
- OpenAI implementation guidance doc
- whitepaper, local node, and governance docs
- MIT license
- deterministic workspace validator
- public-safe local validation proof
- Git-ready ignored-file policy

It does not include a web app, remote service, production API gateway, background
worker, hosted database, or automatic multi-user orchestration.

## Runtime Boundary

UNFABLE v0 should not own model calls by default. It should first make a good
workspace and public-safe node flow for existing models to use. Point any model
at the harness; the commons improves the structure around the model.

When runtime work begins:

- Use the Responses API for OpenAI model calls.
- Default OpenAI model planning to `gpt-5.5` unless the user requests otherwise.
- Store prompts, schemas, and fixtures as repo files.
- Use Structured Outputs through API schema parameters, not prose-only schemas.
- Make state strategy explicit before implementation.
- Keep `store`, data-retention, and transcript handling visible in config.
- Consider the Agents SDK only if UNFABLE needs owned orchestration, approvals,
  tracing, handoffs, or persistent state.

## Leaf Decisions

| Work | Leaf | Reason |
|---|---|---|
| Product contract writing | prompt | Needs judgment and scope synthesis |
| Architecture mapping | prompt | Needs tradeoff selection |
| Workspace validation | script | Deterministic file invariants |
| Token transcript counting | script | Deterministic local validation proof with public-safe defaults |
| Node key generation | script | Random local key, not derived from identity or machine metadata |
| Prompt and schema authoring | prompt + script | Prompt writing needs judgment; schema validation is deterministic |
| Eval scoring | script where possible | Rubrics may need judgment, but fixture checks should be exact |
| Git readiness | script + prompt | Status is mechanical; release notes need judgment |

## Data Boundary

Allowed in Git by default:

- markdown contracts
- stable docs
- templates
- source code
- deterministic scripts
- non-sensitive fixtures
- derived summaries approved for sharing

Ignored or gated by default:

- `.pages`, `.key`, `.numbers`
- `.DS_Store`
- raw local transcripts
- API keys and secrets
- private exports
- generated CSVs with session-level metadata
- node keys derived from identity or machine metadata

The token scanner writes public-safe outputs by default. Exact local paths,
project names, session names, and full timestamps require an explicit private
diagnostic flag and must not be contributed.

## Review Gates

| Gate | Must verify |
|---|---|
| After Stage 01 | Product promise, non-goals, and data boundary are acceptable |
| After Stage 02 | Architecture is small enough for v0 and has clear leaf decisions |
| After Stage 03 | Repo scaffold validates locally |
| After Stage 04 | Runtime decisions do not create unsafe data or API assumptions |
| After Stage 05 | Fixtures and rubrics measure the actual product promise |
| After Stage 06 | Git state, ignored files, and release notes are clean |

## Stage 03 Input Requirements

Stage 03 should use this architecture map to tighten the repo scaffold:

- keep `AGENTS.md` compact
- keep `CONTEXT.md` as the root router
- preserve six numbered stages
- keep validation standard-library only
- ensure local generated token outputs are not tracked
- ensure public-safe output is the default
- include MIT licensing
- add only the minimal files needed for the first Git commit

## Open Architecture Questions

These should be resolved in Stage 04 or later:

- Should the first command-line interface be `unfable node validate`,
  `unfable validate`, or no packaged CLI yet?
- Should token accounting become a named local-node example workflow under
  `examples/`?
- Should runtime state stay stateless by default for privacy, with stateful
  Responses chains as an opt-in?
- What minimal fixture set proves UNFABLE improves work quality rather than only
  reorganizing files?

## Review Decision

Human reviewer chooses one:

- Approved for Stage 03 repo scaffold.
- Revise architecture before Stage 03.
- Narrow v0 scope further before Stage 03.
