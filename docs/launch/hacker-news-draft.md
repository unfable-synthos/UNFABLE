# Hacker News Draft

Title:

```text
Show HN: UNFABLE - a local validation node for public-safe AI reasoning patterns
```

Post:

```text
UNFABLE is an MIT-licensed reasoning commons built around a simple loop:

1. run a local node
2. validate and sanitize on your own hardware
3. review the public-safe bundle
4. contribute voluntarily
5. everyone benefits as the harness improves

The project is deliberately not a leaked-prompt archive, not a model clone, and
not a raw transcript corpus. The angle is "transparency without leaks": preserve
reusable reasoning patterns, redaction rules, rubrics, and model-agnostic prompt
contracts without publishing private logs or hidden provider instructions.

Right now the repo is docs-first plus a small local proof: a scanner that emits
public-safe aggregate usage output by default and requires an explicit private
flag for local diagnostics.

I am looking for feedback on the safety model, contribution-bundle format, and
the smallest useful local node people would actually run.
```

First Comment:

```text
The main design constraint is that v0 should not upload automatically and should
not accept raw logs as public contributions. I am especially interested in
review from people who have built redaction pipelines, reproducible eval
harnesses, or local-first dev tools.
```

Do not post this until:

- the local demo bundle exists
- the sanitizer fixture test exists
- the README has a 60-second quickstart
- the issue templates clearly reject raw private data
- a second person has reviewed the legal/safety boundaries
