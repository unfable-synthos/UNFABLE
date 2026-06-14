# UNFABLE FAQ

## Is UNFABLE a model?

No. UNFABLE is a public reasoning commons and local validation harness. It helps
people structure work, run local checks, sanitize outputs, and contribute
public-safe reasoning patterns. It does not ship model weights.

## Is UNFABLE trying to clone a model?

No. UNFABLE is not a model clone, extraction system, or provider-impersonation
project. It improves the surrounding harness: prompts, rubrics, examples,
redaction rules, and validation loops.

## Does UNFABLE upload my logs?

No. The v0 local node runs locally, produces a public-safe contribution bundle,
and never uploads automatically. The user reviews the bundle before sharing
anything.

## What leaves my machine?

Only what you explicitly decide to share. In v0, a public-safe bundle may include
aggregate counts, anonymized event keys, safe pattern summaries, redaction
counts, and optional pseudonymous node signature metadata.

## What must never leave my machine?

Do not contribute raw prompts, raw outputs, raw transcripts, hostnames,
usernames, absolute paths, machine IDs, account identifiers, private project
names, API keys, secrets, hidden provider instructions, leaked prompts, or
jailbreak material.

## Why would someone contribute?

Because the harness gets better for everyone. Better redaction rules, better
tests, clearer prompts, stronger rubrics, and more public-safe examples improve
results for any model pointed at the harness.

## Are there paid tiers or VIP unlocks?

No. UNFABLE has no paid tiers, no VIP unlocks, no early-access hierarchy, and no
reputation gate.

## Who gets a say?

Everyone who runs a valid node has equal say in provisional governance. A node
key is generated randomly and locally. It is not derived from identity, host
metadata, account data, or transcript content.

## Is this a DAO?

No production DAO claim exists in v0. Equal node governance is a principle and a
local node-key mechanism. Sybil resistance is intentionally deferred until there
is a real network and real governance surface.

## Can I point any model at UNFABLE?

Yes. The harness is model-agnostic. The value is shared structure, not a closed
model dependency.

## Can I use leaked prompts to improve the harness?

No. UNFABLE should be the trustworthy alternative: transparency without leaks.
Use synthetic examples, opt-in public-safe bundles, and local redaction reports.

## What is the tiny demo?

The tiny demo is a synthetic proof of shape. It creates private-looking fake
events in memory, writes a public-safe contribution bundle and redaction report,
and uploads nothing. It is not a full production node.
