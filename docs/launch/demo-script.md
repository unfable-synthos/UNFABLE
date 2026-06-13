# Demo Script

This is the first safe viral demo: local validation without leakage.

## Setup

```bash
git clone https://github.com/unfable-synthos/UNFABLE.git
cd UNFABLE
bash harness/run_harness.sh
```

Expected:

```text
OK UNFABLE workspace validation passed
```

## Public-Safe Local Scan

For the first public demo, use the synthetic tiny demo. It proves the local
validation shape without touching real user transcripts:

```bash
python3 scripts/build_tiny_demo.py --output-dir /tmp/unfable_tiny_demo
```

Show:

- `privacy_mode: public_safe`
- `automatic_upload: false`
- bundle path
- redaction report path

Then inspect the public-safe files:

```bash
python3 -m json.tool /tmp/unfable_tiny_demo/contribution_bundle.json
python3 -m json.tool /tmp/unfable_tiny_demo/redaction_report.json
```

Do not show or create raw transcript files.

## Optional Local Transcript Scan

After the synthetic demo works, a contributor may run the local transcript scan
against their own machine:

```bash
python3 scripts/count_fable_tokens.py --output-dir /tmp/unfable_public_safe_demo
```

Show:

- aggregate counts
- `privacy_mode: public_safe`
- output directory

Do not show private transcript paths or raw logs.

## Inspect The Optional Scan Bundle

```bash
python3 -m json.tool /tmp/unfable_public_safe_demo/fable_token_summary.json
head -5 /tmp/unfable_public_safe_demo/fable_tokens_by_message.csv
```

The important claim is narrow:

> This is not a full network node yet. It is the first proof that UNFABLE tools
> can inspect locally and emit public-safe aggregate artifacts by default.

## Leak Check

Run a local marker scan against the generated demo output. Adapt the marker list
to your own local environment before recording.

```bash
rg -n "username|hostname|private-project|absolute-path|API_KEY|SECRET" \
  /tmp/unfable_tiny_demo /tmp/unfable_public_safe_demo
```

Expected for a clean public demo:

```text
no matches
```

## Closing Line

```text
UNFABLE is not asking people to leak prompts. It is asking people to build the
commons layer around reasoning: local validation, public-safe bundles, and
model-agnostic harnesses anyone can inspect.
```
