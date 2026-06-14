# Tiny Demo Example

The tiny demo is the smallest public-safe proof of the UNFABLE loop:

1. create private-looking synthetic events in memory
2. sanitize them locally
3. write a contribution bundle
4. write a redaction report
5. upload nothing

Run it:

```bash
python3 scripts/build_tiny_demo.py --output-dir /tmp/unfable_tiny_demo
python3 -m json.tool /tmp/unfable_tiny_demo/contribution_bundle.json
python3 -m json.tool /tmp/unfable_tiny_demo/redaction_report.json
```

Expected command output includes:

```text
OK tiny demo bundle built
privacy_mode: public_safe
automatic_upload: false
```

## What It Proves

- A bundle can contain useful aggregate reasoning-pattern structure without raw
  prompt or output text.
- Redaction reports can show what categories were removed without exposing the
  removed values.
- The node can fail if blocked synthetic markers appear in serialized public
  output.
- The demo can be reproduced without reading private local transcripts.

## What It Does Not Prove

- It is not a production local validation node.
- It is not a network submission protocol.
- It is not proof of full privacy against every re-identification attack.
- It is not a governance implementation.

## Files Written

The demo writes:

- `contribution_bundle.json`
- `redaction_report.json`
- `README.txt`

Those files are written to the output directory you choose. They should not be
committed from `/tmp` back into the repo unless they are synthetic fixtures
created intentionally for review.

## Public-Safe Checks

Before showing demo output publicly, scan the output directory for synthetic
blocked values:

```bash
rg -n "example-host|example-user|private-project-alpha|private-project-beta|private-project-gamma|demo-private-token" /tmp/unfable_tiny_demo
```

Expected result: no matches.
