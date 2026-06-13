# Stage 06 - Ship Readiness

## Inputs

| Path | Why |
|---|---|
| `docs/build-plan/local-git-bootstrap.md` | Git and push boundary |
| `stages/05-evaluation-harness/output/eval-report.md` | Verification evidence |
| `docs/safety/compliance-boundaries.md` | Release safety checks |

## Process

1. Run `bash harness/run_harness.sh`.
2. Inspect Git status.
3. Prepare commit or push only if the user explicitly asks.
4. Write release notes or a handoff summary.

## Outputs

| Path | Contents |
|---|---|
| `stages/06-ship-readiness/output/ship-readiness.md` | Check results, Git state, next actions |

## Completion

Stop at local readiness unless the user asks to commit, create a remote, or push.
