# Security And Safety

UNFABLE handles local logs and contribution bundles. Treat that as sensitive
even when the current implementation is only a public-safe proof.

## Do Not Share

Do not paste these into issues, pull requests, discussions, or public bundles:

- raw transcripts
- raw prompts or outputs from private work
- API keys or secrets
- hostnames
- usernames
- absolute paths
- machine IDs
- private project names
- account identifiers

## Reporting A Problem

For now, report safety issues with synthetic examples. If a bug requires private
material to explain, reduce it to fake data that preserves the bug shape.

Good report:

```text
The sanitizer failed to redact a path shaped like /home/example/project/file.md.
Here is a fake fixture that reproduces it.
```

Bad report:

```text
Here is my real transcript and API key.
```

## Safety Expectations

UNFABLE should never:

- upload automatically
- emit public bundles with local identity markers
- redistribute raw transcripts
- claim model cloning
- claim export-control circumvention
- encourage jailbreaks or provider policy bypass

Run the validation harness before publishing changes:

```bash
bash harness/run_harness.sh
```

For sanitizer behavior, use `docs/safety/redaction-policy-v0.md` as the
canonical public-safe rule set.
