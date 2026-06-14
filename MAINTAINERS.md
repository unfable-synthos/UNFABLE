# UNFABLE Maintainer Notes

Start here when resuming UNFABLE.

## Current State

UNFABLE is a public, always-free reasoning commons. The project is MIT licensed,
local-first, and built around public-safe contribution bundles rather than raw
logs, leaked prompts, or model cloning.

The local repo has neutral commit metadata:

```text
UNFABLE Contributors <contributors@unfable.invalid>
```

The public remote is:

```text
https://github.com/unfable-synthos/UNFABLE.git
```

Local history may be ahead of the remote if recent maintainer, launch, or demo
commits have not been pushed yet. Do not push with a personal GitHub actor.

## Resume Commands

```bash
git status --short --branch
bash harness/run_harness.sh
python3 scripts/build_tiny_demo.py --output-dir /tmp/unfable_tiny_demo
```

Expected validator output:

```text
OK UNFABLE workspace validation passed
```

Expected tiny demo output:

```text
OK tiny demo bundle built
privacy_mode: public_safe
automatic_upload: false
```

## Privacy Rules

Do not publish:

- leaked system prompts
- hidden provider instructions
- raw private transcripts
- API keys or secrets
- usernames, hostnames, machine IDs, or absolute paths
- private project names
- model-cloning claims
- jailbreak or policy-bypass material

Keep `.env` local and ignored.

## Next Best Move

Finish one crisp demo loop before broad launch:

1. Run the tiny synthetic demo.
2. Show the contribution bundle.
3. Show the redaction report.
4. Run a leak-marker scan against the output.
5. Invite trusted technical review before posting broadly.

The launch frame is:

```text
transparency without leaks
```

See `docs/maintainers/2026-06-14_current-state.md` for the full current-state
notes.
