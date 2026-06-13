# Stage 04 - Runtime Design

## Inputs

| Path | Why |
|---|---|
| `stages/02-architecture-map/output/architecture-map.md` | Runtime requirements |
| `docs/openai/current-openai-guidance.md` | GPT-5.5, Responses, and Agents SDK guidance |
| `docs/safety/compliance-boundaries.md` | Data and misuse limits |

## Process

1. Decide whether the next runtime step needs Responses API or Agents SDK.
2. Define prompts as versioned code or markdown contracts.
3. Define structured outputs and state strategy.
4. Identify API keys, secrets, and data-retention settings without storing them.

## Outputs

| Path | Contents |
|---|---|
| `stages/04-runtime-design/output/runtime-design.md` | Runtime contract and API boundary |

## Completion

Human reviews the output before `stages/05-evaluation-harness/`.
