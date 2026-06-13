# Stage 03 - Repo Scaffold

## Inputs

| Path | Why |
|---|---|
| `stages/02-architecture-map/output/architecture-map.md` | Approved implementation shape |
| `docs/build-plan/local-git-bootstrap.md` | Local repo rules |
| `_config/verification-contract.md` | Required verification behavior |

## Process

1. Create or update repo files needed by the architecture map.
2. Keep rich source files out of Git unless explicitly approved.
3. Add deterministic scripts for mechanical checks.
4. Run the harness and record failures in the output.

## Outputs

| Path | Contents |
|---|---|
| `stages/03-repo-scaffold/output/scaffold-report.md` | Files changed, checks run, blockers |

## Completion

Human reviews the output before `stages/04-runtime-design/`.
