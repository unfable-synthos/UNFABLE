# Quiet Launch Checklist

UNFABLE should get attention because it gives people a clean way to improve AI
reasoning infrastructure without publishing leaks, private logs, or hidden
provider prompts.

The launch sequence is intentionally quiet first:

1. Prove the local node loop with a fake or public-safe bundle.
2. Ask a small technical circle to review the safety model.
3. Fix confusing docs, broken commands, and attribution gaps.
4. Publish a short demo video or terminal transcript.
5. Post more broadly only after the demo is reproducible.

## Hard Red Lines

Do not publish:

- leaked system prompts
- hidden provider instructions
- raw private transcripts
- private project names
- API keys or secrets
- usernames, hostnames, machine IDs, or absolute paths
- jailbreak or policy-bypass material
- claims that UNFABLE can clone a model
- claims that UNFABLE bypasses export controls or provider policies

## Launch Readiness

Before sharing outside a small trusted group:

```bash
bash harness/run_harness.sh
python3 scripts/count_fable_tokens.py --output-dir /tmp/unfable_public_safe_demo
```

Then manually verify the generated bundle has no local identity markers.

## Public Message

Use this frame:

> UNFABLE is transparency without leaks: a local validation node and public-safe
> reasoning commons that lets people improve model-agnostic harnesses without
> publishing private logs or hidden prompts.

Avoid this frame:

> UNFABLE publishes what providers hide.

That second frame is more explosive, but it pulls the project into takedown,
trust, and safety fights that do not help the commons.
