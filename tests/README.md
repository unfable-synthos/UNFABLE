# Tests

Future tests should cover:

- stage contract validation
- prompt contract fixtures
- structured output schemas
- safety boundary regressions
- runtime state handling
- local-node sanitizer fixtures using fake JSONL data with usernames, absolute
  paths, secrets, and private project names
- public bundle checks that reject hostnames, machine IDs, raw transcripts, API
  keys, and private path fragments

The current repo-level check is:

```bash
bash harness/run_harness.sh
```
