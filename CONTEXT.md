# UNFABLE Router

Use this file to choose the next stage. Stages run in numeric order unless the
user explicitly redirects.

## Intent To Stage

| If the user wants to... | Go to |
|---|---|
| Clarify what UNFABLE is, is not, and must ship | `stages/01-product-contract/` |
| Turn the product contract into architecture | `stages/02-architecture-map/` |
| Create or update repo files, package shape, and scripts | `stages/03-repo-scaffold/` |
| Design model/API/runtime integration | `stages/04-runtime-design/` |
| Build evaluation fixtures, rubrics, and checks | `stages/05-evaluation-harness/` |
| Prepare branch, commit, GitHub push, release notes, or handoff | `stages/06-ship-readiness/` |
| Check whether the repo is currently sane | `harness/run_harness.sh` |

## Shared References

| Path | Purpose |
|---|---|
| `docs/product/unfable-product-brief.md` | Product origin, mission, user-facing promise |
| `docs/whitepaper/unfable-reasoning-commons.md` | Canonical public commons narrative |
| `docs/architecture/icm-derived-folder-model.md` | ICM-derived filesystem architecture |
| `docs/node/local-validation-node-spec.md` | Public-safe local node behavior |
| `docs/governance/equal-node-governance.md` | Equal node governance framing |
| `docs/openai/current-openai-guidance.md` | Current OpenAI guidance shaping implementation |
| `docs/safety/compliance-boundaries.md` | Compliance, privacy, and misuse boundaries |
| `_config/verification-contract.md` | Evidence-before-claim rule |
| `_config/voice-and-conventions.md` | Project tone and file conventions |

## Done Condition

```bash
bash harness/run_harness.sh
```
