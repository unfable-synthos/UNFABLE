# Local Git Bootstrap Plan

UNFABLE should become a clean local Git repo before any remote push.

## Bootstrap Steps

1. Initialize Git locally.
2. Keep the Pages source handoff ignored unless the user explicitly wants to
   version it.
3. Track markdown docs, stage contracts, scripts, source placeholders, license,
   and tests.
4. Run `bash harness/run_harness.sh`.
5. Inspect `git status --short`.
6. Commit only when the user asks.
7. Push only when the user asks and a remote exists or is explicitly created.

## Initial Done Condition

```bash
bash harness/run_harness.sh
```

The check must validate:

- required root files exist
- required docs exist
- whitepaper, node, and governance docs exist
- MIT license exists
- upstream attribution notice exists
- non-MIT upstreams are credited without vendoring their source
- stage directories are zero-padded and monotonic
- each stage has `CONTEXT.md`, `references/`, and `output/`
- each stage contract includes Inputs, Process, Outputs, and Completion
- safety and OpenAI docs are present

## First Milestone

The first milestone is not a production app. It is a repo that can safely receive
implementation work:

- mission and non-goals are documented
- no-tier commons model is documented
- public-safe local node behavior is documented
- upstream credit is documented without local/private identifiers
- license boundaries are explicit for Bitcoin Core, TRIBE v2, MiroFish, and the
  folder-as-program reference
- source boundaries are explicit
- OpenAI implementation defaults are current
- stage workflow is in place
- local validation is green
