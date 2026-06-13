# Local Validation Node Spec

## Purpose

The UNFABLE local validation node lets a contributor inspect user-owned logs on
their own hardware, produce a sanitized contribution bundle, and decide whether
to share it. It is local-first and review-first. Any model can be pointed at the
UNFABLE harness; the goal is better model behavior through better shared
structure, not a new closed model.

## v0 Behavior

- Runs locally only.
- Reads only paths explicitly provided by the user or documented defaults.
- Produces a public-safe contribution bundle.
- Produces a redaction report.
- Never uploads automatically.
- Never includes hostnames, usernames, absolute paths, machine IDs, raw
  transcripts, API keys, secrets, or private project names in public output.

## Contribution Bundle v0

The public-safe bundle may include:

- aggregate counts
- anonymized message or session keys
- coarse timestamps such as local day
- model family labels when safe
- sanitized reasoning-pattern summaries
- redaction report counts
- optional pseudonymous node signature

The bundle must not include raw prompt text, raw output text, raw transcript
lines, local paths, or private project labels.

## Node Key

The node key is owned by the person running the node. Everyone who runs a valid
node has equal say in provisional governance. The key is generated randomly and
locally. It must not be derived from:

- hostname
- username
- machine ID
- local path
- transcript content
- account identifier

The key can sign a contribution bundle later, but v0 may ship without network
submission or signature verification.

## Current Proof

`scripts/count_fable_tokens.py` is the first proof of local validation. It scans
local transcript files, deduplicates streamed usage records, and writes
public-safe aggregate outputs by default. It is not a full contribution node yet.

## Private Diagnostics

Exact project names, session names, source roots, and raw transcript references
are private diagnostics. Tools may expose them behind explicit flags, but those
outputs must be labeled private and must not be treated as contribution bundles.
