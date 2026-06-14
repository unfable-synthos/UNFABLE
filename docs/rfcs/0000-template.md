# RFC 0000: Title

- Status: Draft
- Author: Public contributor key or GitHub handle
- Created: YYYY-MM-DD
- Area: node | bundle-schema | sanitizer | governance | docs | launch | other

## Summary

Describe the change in one short paragraph.

## Motivation

Explain the problem this solves for the reasoning commons. Prefer concrete user
or maintainer pain over abstract preference.

## Proposal

Describe the change clearly enough that another contributor could implement or
review it. Include file paths, schema fields, commands, or examples when useful.

## Public-Safe Data Impact

State whether this change touches local logs, contribution bundles, redaction
reports, node keys, or generated examples.

The proposal must preserve:

- no automatic upload
- no raw transcripts in public bundles
- no hostnames, usernames, absolute paths, machine IDs, API keys, secrets, or
  private project names in public output
- no hidden provider instructions or leaked prompts
- no model-cloning, jailbreak, or policy-bypass material

## Governance Impact

State whether the change affects equal node governance. If it does, explain how
it preserves the principle that everyone who runs a valid node has equal say.

## Compatibility

Describe whether existing bundles, docs, scripts, fixtures, or commands need to
change. If this is a breaking change, explain the migration path.

## Alternatives Considered

List the best reasonable alternatives and why this proposal chooses a different
path.

## Test Plan

List the commands or review steps needed before merge.

```bash
bash harness/run_harness.sh
python3 -m py_compile scripts/build_tiny_demo.py scripts/validate_workspace.py scripts/count_fable_tokens.py
```

## Rollout Plan

Describe whether the change lands as docs-only, local-only, optional node
behavior, or required node behavior.

## Open Questions

List unresolved questions. Use this section honestly; do not overclaim
production readiness.
