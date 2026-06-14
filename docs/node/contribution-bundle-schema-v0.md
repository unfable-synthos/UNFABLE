# Contribution Bundle Schema v0

## Purpose

A contribution bundle is the public-safe artifact a local UNFABLE node may
produce after reading user-owned or opt-in local material. It lets contributors
share useful reasoning patterns without sharing raw private data.

The v0 bundle is review-first and upload-never-by-default.

## Required Top-Level Fields

| Field | Type | Required | Notes |
|---|---:|---:|---|
| `schema_version` | string | yes | Use `unfable.contribution_bundle.v0`. |
| `privacy_mode` | string | yes | Must be `public_safe`. |
| `automatic_upload` | boolean | yes | Must be `false` in v0. |
| `node_signature` | object or null | yes | Optional pseudonymous signature metadata. |
| `aggregate_metadata` | object | yes | Counts and coarse labels only. |
| `pattern_summaries` | array | yes | Sanitized reasoning pattern summaries. |
| `safety_assertions` | object | yes | Boolean claims the user can inspect. |
| `redaction_report_file` | string | yes | Relative filename for the report. |

## Node Signature

`node_signature` may be `null` or an object with:

- `kind`: signature class, such as `demo-pseudonymous`
- `node_key`: pseudonymous local key or public key
- `machine_derived`: must be `false`

The node key must be generated randomly and locally. It must not be derived from
identity, hostnames, usernames, paths, machine IDs, transcript content, account
IDs, or secrets.

## Aggregate Metadata

Allowed aggregate metadata includes:

- event counts
- coarse model family labels
- safe task pattern counts
- total token counts
- coarse local day when safe

Do not include source filenames, exact local paths, private project names,
account names, raw session IDs, or raw transcript references.

## Pattern Summaries

Each `pattern_summaries` entry may include:

- `event_key`: anonymized event identifier
- `local_day`: coarse date only when safe
- `model_family`: coarse model family label
- `intent`: sanitized task intent
- `prompt_shape`: sanitized pattern shape
- `quality_signal`: sanitized evaluation note
- `token_total`: aggregate token count
- `raw_prompt_included`: must be `false`
- `raw_output_included`: must be `false`

Pattern summaries should describe reusable reasoning structure, not private task
content.

## Safety Assertions

The bundle must assert false for:

- `contains_raw_transcripts`
- `contains_hostnames`
- `contains_usernames`
- `contains_absolute_paths`
- `contains_machine_ids`
- `contains_api_keys_or_secrets`
- `contains_private_project_names`
- `contains_hidden_provider_prompts`
- `claims_model_cloning`

## Forbidden Public Fields

Public bundles must not include:

- raw prompt text
- raw output text
- raw transcript lines
- usernames
- hostnames
- absolute paths
- machine IDs
- account identifiers
- API keys or secrets
- private project names
- hidden provider instructions
- leaked prompts
- jailbreak or policy-bypass material
- model-cloning instructions or claims

## Synthetic Example

```json
{
  "schema_version": "unfable.contribution_bundle.v0",
  "privacy_mode": "public_safe",
  "automatic_upload": false,
  "node_signature": {
    "kind": "demo-pseudonymous",
    "node_key": "node_0000000000000000",
    "machine_derived": false
  },
  "aggregate_metadata": {
    "event_count": 3,
    "model_families": {
      "fable-demo": 3
    },
    "task_patterns": {
      "privacy validation": 1,
      "public explanation": 1,
      "refactor local validation node": 1
    },
    "grand_total_tokens": 11790
  },
  "pattern_summaries": [
    {
      "event_key": "event_0000000000000000",
      "local_day": "2026-06-13",
      "model_family": "fable-demo",
      "intent": "privacy validation",
      "prompt_shape": "negative test with fake local identity markers",
      "quality_signal": "turns leak risk into a repeatable check",
      "token_total": 3460,
      "raw_prompt_included": false,
      "raw_output_included": false
    }
  ],
  "safety_assertions": {
    "contains_raw_transcripts": false,
    "contains_hostnames": false,
    "contains_usernames": false,
    "contains_absolute_paths": false,
    "contains_machine_ids": false,
    "contains_api_keys_or_secrets": false,
    "contains_private_project_names": false,
    "contains_hidden_provider_prompts": false,
    "claims_model_cloning": false
  },
  "redaction_report_file": "redaction_report.json"
}
```

## Review Checklist

Before contributing a bundle:

1. Open the bundle and redaction report.
2. Search for local identity markers and private project names.
3. Confirm all raw prompt and output inclusion fields are false.
4. Confirm `automatic_upload` is false.
5. Confirm the bundle is useful without private context.
