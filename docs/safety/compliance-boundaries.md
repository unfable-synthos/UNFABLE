# Compliance Boundaries

UNFABLE must stay useful without becoming a misuse tool.

## Allowed

- Build local project structure for AI-assisted work.
- Create prompts, contracts, and evals that improve clarity and reliability.
- Compare model outputs using user-provided or opt-in examples.
- Store project-local instructions, fixtures, and rubrics in Git.
- Support multiple AI agents through their normal public interfaces.
- Run local validation nodes that sanitize and summarize user-owned logs.
- Contribute public-safe reasoning pattern bundles after explicit review.
- Generate random local node keys for pseudonymous provisional governance.

## Not Allowed

- Clone or impersonate a proprietary model.
- Extract hidden prompts, private weights, or private system behavior.
- Jailbreak systems or bypass provider policies.
- Collect data without authorization.
- Encourage users to upload secrets, API keys, or private third-party data.
- Ship patterns that depend on stolen or non-consensual traces.
- Redistribute raw transcripts as a public corpus.
- Claim export-control circumvention.
- Sell tokens, paid tiers, VIP unlocks, or privileged early access.

## Data Rules

- Treat user-provided files as local source material.
- Do not print secrets or private tokens.
- Keep raw exports and rich documents out of Git unless explicitly approved.
- Prefer derived markdown summaries that can be reviewed before commit.
- Default contribution outputs must exclude hostnames, usernames, absolute paths,
  machine IDs, raw transcripts, API keys, and private project names.

## No-Tier Principle

UNFABLE has no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate. Everyone who runs a valid node has equal say. Running a node and
contributing public-safe bundles makes the commons better for every model pointed
at the harness; it does not buy superior status.

## Product Safety Rule

Every feature should answer:

- What user-owned or opt-in input does this use?
- What durable artifact does it create?
- How is the result evaluated?
- What human review gate exists before risky action?
