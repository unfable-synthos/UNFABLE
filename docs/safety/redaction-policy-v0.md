# Redaction Policy v0

## Purpose

The redaction policy defines what a local UNFABLE node must remove before any
artifact can be considered public-safe. The policy protects contributors,
projects, providers, and downstream readers while preserving useful reasoning
patterns.

## Default Posture

Assume local logs are sensitive. The node may read user-owned or opt-in material
locally, but public output must be derived, sanitized, and reviewable. Uploading
is never automatic in v0.

## Must Remove

Remove these categories from public bundles:

- raw prompts
- raw model outputs
- raw transcript lines
- hostnames
- usernames
- absolute paths
- machine IDs
- account identifiers
- API keys and secrets
- private project names
- credential-like values
- hidden provider instructions
- leaked prompts
- jailbreak or policy-bypass content
- model-cloning instructions or claims

## Allowed After Sanitization

Public-safe bundles may include:

- aggregate counts
- coarse model family labels
- coarse dates when safe
- anonymized event keys
- sanitized reasoning intent labels
- sanitized prompt-shape summaries
- sanitized quality signals
- redaction counts
- optional pseudonymous node signature metadata

## Redaction Report

Every contribution bundle should have a redaction report. The report should
include:

- schema version
- source material class, such as synthetic fixture or local user-owned logs
- whether raw input was written to disk
- whether automatic upload occurred
- removed field counts
- removed category names

The report must not include the removed raw values.

## Node Key Rule

Node keys must be random and local. They must not be derived from hostnames,
usernames, paths, machine IDs, account identifiers, transcript content, private
project names, or provider credentials.

## Public-Safe Assertion

A bundle is not public-safe unless the contributor can inspect it and confirm:

- raw prompt text is absent
- raw output text is absent
- local identity markers are absent
- private project labels are absent
- secrets are absent
- hidden provider prompts are absent
- the bundle makes no model-cloning or policy-bypass claim

## Synthetic Fixtures

Use fake private-looking data for tests and demos. Synthetic fixtures should
exercise the sanitizer with fields shaped like hostnames, usernames, paths,
secrets, and private project names without using real private values.

## Failure Behavior

If redaction fails, the node should fail closed:

- do not write a public bundle
- do not upload anything
- report the failed category without printing the raw value
- ask the contributor to inspect locally

## v0 Limits

This policy defines the first public-safe bar. It is not a complete privacy
proof, production governance system, or guarantee against every possible
re-identification attack. Treat improvements to sanitizer tests and bundle
review as high-value contributions.
