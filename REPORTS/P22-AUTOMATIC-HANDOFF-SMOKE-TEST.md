# REPORT P22 — AUTOMATIC HANDOFF SMOKE TEST

- Verdict: PARTIAL
- Task commit: 0e8c6015fd925c4307afa6890bec953474ea4fdd, parent d32d88e8966715c3bf9555e299931ea44a4a7f5e VERIFIED
- Delivery: NOT automatic. Watcher polls returned HTTP 403 (unauthenticated GitHub API rate limit) for 5 consecutive polls; task found manually after Luca asked. Criterion NOT_VERIFIED/FAILED.
- Watcher: enabled, 900s interval VERIFIED. Fix applied after test: git ls-remote instead of REST API (no rate limit), wake on any new HEAD, worker validates task vs report.
- Broker allowlist: REPORTS/*.md only; synthetic disallowed path test run separately, rejected.
- Approval card: none for this publication.
- PAPER €0.
