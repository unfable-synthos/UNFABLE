# ICM-Derived Folder Model

UNFABLE borrows a filesystem-as-program shape from read-only reference material
without copying private repo state as product code. The important pattern is that
the folder structure is part of the program.

## Five Layers

| Layer | UNFABLE location | Purpose |
|---|---|---|
| L0 | `AGENTS.md` | Agent identity and compact operating rules |
| L1 | `CONTEXT.md` | Root router from user intent to stage |
| L2 | `stages/NN-name/CONTEXT.md` | Stage contract: inputs, process, outputs |
| L3 | `_config/`, `docs/`, `references/` | Stable rules and reusable knowledge |
| L4 | `stages/*/output/` | Per-run artifacts and review packets |

For the commons model, the local validation node is a script-leaf that reads
private local transcripts, writes public-safe summaries, and leaves contribution
approval to the user.

The harness remains model-agnostic. Any model can be pointed at the UNFABLE
folder contract and benefit from the shared structure, rubrics, and validation
loops.

## Stage Contract Rule

Every stage has:

- Inputs: what to read and why.
- Process: the work to perform.
- Outputs: files to create or update.
- Completion: where the next review packet goes.

Contracts should stay small. If a stage needs lots of background, move that
background into references or docs and link it.

## Prompt Leaf Versus Script Leaf

- Prompt leaf: use when language-model judgment, synthesis, or interpretation is
  required.
- Script leaf: use when deterministic local code can do the work exactly.

UNFABLE should not use prompts for mechanical validation, formatting, or file
checks when a script can provide a stronger signal.

## Review Gates

Human review is a product feature, not a delay. A stage can produce output, but
the next stage should treat that output as reviewable input rather than hidden
state.

## Reference Source Boundary

Read-only reference material was used only to identify the folder-as-program
shape:

- `fable_engine/AGENTS.md`
- `fable_engine/CONTEXT.md`
- `fable_engine/README.md`
- `fable_engine/_config/verification-contract.md`
- `fable_engine/_kb/ENGINE_FILE_MAP.md`

No public UNFABLE artifact should include personal names, absolute local paths,
hostnames, raw transcripts, secrets, or private project names.
