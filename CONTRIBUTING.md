# Contributing To UNFABLE

UNFABLE is built by people running nodes, validating locally, and sharing only
public-safe reasoning patterns. The contribution model is always free and
equal-node by default.

## The Hook

Point any model at the harness and it should work better because the surrounding
structure is better. Your contribution improves the prompts, rubrics, node
checks, examples, and safety rules that everyone uses.

No paid tiers. No VIP unlocks. No early-access hierarchy. No reputation gate.

## What To Contribute

Good first contributions:

- safer local-node redaction rules
- fake sanitizer fixtures
- clearer prompt contracts
- better evaluation rubrics
- public-safe example bundles
- RFCs for material node, schema, governance, or sanitizer changes
- docs that help nontechnical node runners understand what is leaving their
  machine
- tests that prove private identifiers are not emitted

Do not contribute:

- raw transcripts
- private logs
- API keys or secrets
- private project names
- hostnames, usernames, absolute paths, or machine identifiers
- model-cloning instructions
- jailbreak or policy-bypass material

## Public-Safe Bundle Rule

A contribution bundle is public-safe only when a contributor can inspect it and
see that it contains no raw private data. Aggregate counts, anonymized keys,
redaction reports, and sanitized pattern summaries are acceptable. Raw prompt and
output text is not acceptable in v0.

## Local Node Rule

The node runs locally first. It should not upload automatically. The contributor
reviews the output before sharing anything.

## Governance

Everyone who runs a valid node has equal say. A node key is a random local key
for provisional participation, not a ranking, badge, token, or paid credential.

## Pull Requests

Before opening a pull request:

```bash
bash harness/run_harness.sh
```

PRs should explain:

- what changed
- why it improves the commons
- how it avoids private-data leakage
- what command was run to verify it

Use `docs/rfcs/0000-template.md` for material changes to node behavior, bundle
schema, sanitizer policy, governance, or public launch posture.

## Issues

Use issues for public-safe discussion only. If a report requires private logs,
describe the shape of the problem with synthetic examples instead.
