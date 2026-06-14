# UNFABLE Current-State Handoff

## One-Line Summary

UNFABLE is an MIT-licensed reasoning commons for local validation and
public-safe contribution bundles: transparency without leaks.

## Public Identity

- Public repo owner: `unfable-synthos`
- Public repo: `https://github.com/unfable-synthos/UNFABLE`
- Commit identity: `UNFABLE Contributors <contributors@unfable.invalid>`
- GitHub commit association: should remain unlinked to a personal account
- Public launch frame: `transparency without leaks`

Do not push from a personal GitHub account. GitHub records the actor account on
repo creation, push events, Actions, and public activity feeds.

## Local Git State To Expect

Recent local commits:

```text
d7b20a3 Add tiny public-safe demo
9f7937b Add safe launch kit
da0ff9f Ignore local environment files
18f2d85 Add UNFABLE ring icon assets
5563298 Bootstrap UNFABLE reasoning commons
```

The local repo may be ahead of `origin/main` until a fresh neutral token/session
is used to push. If pushing, use only the neutral owner and verify:

```bash
git remote -v
git log -1 --pretty=fuller
bash harness/run_harness.sh
```

## What Exists

- `README.md`: public landing page, ring icon, launch frame, tiny demo commands
- `docs/whitepaper/unfable-reasoning-commons.md`: canonical reasoning commons doc
- `docs/node/local-validation-node-spec.md`: local node contract
- `docs/governance/equal-node-governance.md`: equal node governance framing
- `docs/launch/`: safe viral launch kit
- `scripts/build_tiny_demo.py`: synthetic public-safe bundle demo
- `scripts/count_fable_tokens.py`: local public-safe aggregate scanner
- `scripts/validate_workspace.py`: structural and safety validator
- `assets/brand/`: dark-backed ring icon and transparent cutouts

## Tiny Demo

The tiny demo is the first public proof. It uses synthetic private-looking data
in memory and writes only public-safe artifacts.

Run:

```bash
python3 scripts/build_tiny_demo.py --output-dir /tmp/unfable_tiny_demo
python3 -m json.tool /tmp/unfable_tiny_demo/contribution_bundle.json
python3 -m json.tool /tmp/unfable_tiny_demo/redaction_report.json
```

Expected output includes:

```text
privacy_mode: public_safe
automatic_upload: false
```

The bundle should contain aggregate metadata, safe pattern summaries,
pseudonymous event keys, and safety assertions. It should not contain raw prompt
or output text.

## Verification

Run:

```bash
bash harness/run_harness.sh
python3 -m py_compile scripts/build_tiny_demo.py scripts/validate_workspace.py scripts/count_fable_tokens.py
```

Optional generated-output leak check:

```bash
rg -n "example-host|example-user|private-project-alpha|private-project-beta|private-project-gamma|demo-private-token" /tmp/unfable_tiny_demo
```

Expected: no matches.

## Legal And Safety Boundary

UNFABLE should not ingest, vendor, link as a dependency, or build launch energy
around leaked system-prompt archives. The clean distinction is:

- yes: public-safe reasoning patterns
- yes: synthetic fixtures
- yes: local redaction reports
- yes: model-agnostic harnesses
- no: hidden provider instructions
- no: leaked prompts
- no: raw logs
- no: model cloning
- no: jailbreak or policy-bypass material

The project can be viral by being the trustworthy alternative:

```text
AI transparency without leaked prompts.
```

## Launch Order

Do this before broad posting:

1. Push the local launch/demo commits from the neutral GitHub actor.
2. Confirm Actions passes.
3. Record a short terminal demo using only synthetic output.
4. Ask two or three trusted technical reviewers for feedback.
5. Fix unclear docs or sanitizer concerns.
6. Then share with creators.
7. Post to Hacker News only after the demo is reproducible and reviewed.

## Open Risks

- The neutral GitHub token may need to be refreshed before push.
- Public posting will invite scrutiny of the safety model.
- The current tiny demo proves shape, not a full production node.
- Sybil resistance for governance remains explicitly deferred.

## Do Not Forget

The advantage is not leaked data. The advantage is shared structure:

```text
Run the node. Review the bundle. Share only what is public-safe. Point any model
at the harness.
```
