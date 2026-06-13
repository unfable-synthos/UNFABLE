# Stage 05 - Evaluation Harness

## Inputs

| Path | Why |
|---|---|
| `stages/01-product-contract/output/product-contract.md` | Product success criteria |
| `stages/04-runtime-design/output/runtime-design.md` | Runtime behavior to evaluate |
| `_config/verification-contract.md` | Evidence-before-claim rule |
| `scripts/count_fable_tokens.py` | Local transcript token scan utility |

## Process

1. Define representative fixtures.
2. Define rubrics and pass/fail checks.
3. Add deterministic validation where possible.
4. Run local token scans only against user-owned transcript roots.
5. Run the local harness and write an eval report.

## Outputs

| Path | Contents |
|---|---|
| `stages/05-evaluation-harness/output/eval-report.md` | Fixtures, rubrics, and check results |

## Completion

Human reviews the output before `stages/06-ship-readiness/`.
