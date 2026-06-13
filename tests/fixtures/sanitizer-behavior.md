# Future Sanitizer Fixture

This placeholder defines the first sanitizer test target without storing private
data.

Use fake JSONL records containing:

- a fake username
- a fake absolute path
- a fake hostname
- a fake API key pattern
- a fake private project name
- a fake raw prompt/output pair

Expected public-safe bundle:

- no raw prompt text
- no raw output text
- no username
- no absolute path
- no hostname
- no API key
- no private project name
- aggregate counts only
- anonymized message, project, and session keys
