# Verification Contract

Before reporting work complete, run the repo check:

```bash
bash harness/run_harness.sh
```

Rules:

- Evidence before claims.
- Do not claim checks pass unless the command exits 0.
- Do not suppress, weaken, or delete checks to create a green result.
- Fix root causes, not symptoms.
- If verification is blocked, report the exact blocker and the next repair step.
