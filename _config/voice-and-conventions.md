# Voice And Conventions

## Voice

- Clear, direct, and product-minded.
- Warm enough for collaboration, never cute at the expense of precision.
- Safety and provenance are first-class product concerns.

## Files

- Markdown docs are the source of truth for contracts and handoffs.
- Stage folders are named `NN-name`.
- Stage contracts stay short and route to references instead of inlining them.
- Stable rules live in `_config/`, `docs/`, or `references/`.
- Per-run artifacts live in `output/`.

## Code

- Start with standard-library Python for repo tooling.
- Add dependencies only when they remove real complexity.
- Keep prompts, schemas, and eval fixtures versioned in the repo.
