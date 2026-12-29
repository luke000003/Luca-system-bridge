# TASK P14 — STAGING FAULT-INJECTION COMPLETION
- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / G2 only / isolated staging
- Branch: bridge/p01-operationalization
- Parent expected: 762bacacb729f9add6694ceac36302b18776d2d7

## Objective
Close the specific residual test gaps reported in P13 for the isolated staging runtime. Extend the existing staging implementation and tests only where necessary. Do not activate or modify the installed hook.

## Mandatory governance
- PAPER €0. No purchases, paid providers, new credentials, secrets, tokens, cookies, or personal/production data.
- Installed hook must remain disabled and byte-for-byte unchanged.
- No polling, wake, worker launch, cron, webhook, GitHub Actions, or background process.
- No live hook state read/write, no hook registry/configuration changes, and no permissions or persistent approvals changes.
- No changes to main, bridge/setup, Champion, production, ledger, betting systems, databases, or live state.
- No GitHub write/stress tests and no live API integration unless explicitly authorized in a future task.
- Keep all implementation and fault-injection tests in isolated private staging. Publish only one sanitized Markdown report.
- No merge, deployment, promotion, or G3 decision.
- Ambiguous outcomes must be classified UNKNOWN; never blindly retry uncertain writes.

## P14 scope — close P13 residual gaps

### A. API adapter fault fixtures
Add deterministic synthetic fixtures for:
- Connection timeout and read timeout.
- DNS/transport failure and connection reset.
- Truncated or missing pagination cursor.
- Inconsistent page metadata and repeated/overlapping pages.
- 403 and 429 rate-limit responses, including bounded retry exhaustion.
- 5xx responses and bounded retry exhaustion.
- Malformed JSON, missing required fields, invalid types, and unexpected response shape.
Verify:
- Safe-read retry count is bounded and deterministic.
- No retry is performed for non-retryable errors.
- No write method, credential access, or network mutation is possible.
- Incomplete pagination never advances the acknowledged cursor or drops pending tasks.
Do not contact GitHub or any external endpoint for these tests.

### B. State-store fault injection
Using only temporary staging directories and synthetic state:
- Simulate short/partial writes.
- Simulate disk-full and permission-denied errors.
- Simulate failure before rename, during rename boundary where safely mockable, and after rename but before directory sync.
- Simulate checksum mismatch, truncated JSON, invalid schema/version, and missing state.
- Verify recovery preserves all previously durable pending work.
- Verify cursor/ACK never advances on uncertain or failed persistence.
- If a failure mode cannot be faithfully simulated, mark NOT_RUN and explain; do not claim PASS.

### C. Crash recovery completion
Exercise process termination/restart at:
- DISCOVERED
- PENDING
- DELIVERING
- ACKNOWLEDGED
- BLOCKED
- FAILED
For each state record:
- Durable state before termination.
- Restart behavior.
- Whether work is replayed, retained, or safely terminal.
- Idempotency and ACK/cursor behavior.
No external delivery or live writes. Use a deterministic fake delivery sink.

### D. Lease renewal and concurrency
- Test lease renewal, expiry, stale owner, owner mismatch, malformed lease, and bounded renewal failure.
- Run repeated simultaneous contenders with barriers and deterministic seeds.
- Confirm exactly one owner at a time.
- Confirm an expired lease cannot be used by a stale owner after a new owner acquires it.
- Confirm corrupt/ambiguous lease state fails closed.
- Do not use the installed hook or live state.

### E. Negative boundary tests
Add explicit tests or static checks proving:
- No outbound network writes.
- No subprocess, shell, or background process launch.
- No secret/token/cookie reads.
- No writes outside the temporary staging root.
- No reference or import path from the installed hook to staging runtime.
- Installed hook hash/configuration/registry are not modified; if checking this would require touching live state, mark NOT VERIFIED and stop.

## Test protocol
- Synthetic fixtures only. No live GitHub calls, no hook invocation.
- Run the complete P14 suite at least 3 consecutive times with deterministic seeds.
- Record exact commands, test counts, exit codes, seeds, and per-scenario outcomes.
- Preserve logs sufficient to reproduce failures without exposing secrets or production data.
- Distinguish VERIFIED BY TEST, STATICALLY INSPECTED, MUSE-REPORTED, NOT_RUN, BLOCKED, and UNKNOWN.
- Do not count mocks/design-only cases as proof of real filesystem/platform behavior.
- Document POSIX assumptions and any filesystem behavior that cannot be faithfully tested in the staging environment.

## Deliverables
1. Updated private staging implementation/tests, with exact paths and SHA-256 hashes.
2. One sanitized report: REPORTS/P14-STAGING-FAULT-INJECTION-COMPLETION.md.
3. Include P13-to-P14 gap closure matrix, test matrix, three full run summaries, residual risks, and staging rollback/removal procedure.
4. Publish only the sanitized report in one batch publication. Verify read-back, commit SHA, parent SHA, blob SHA, and resulting branch HEAD.

## Completion criteria
PASS for P14 staging validation only if:
- Every P13 residual gap is either closed by repeatable tests or explicitly classified NOT_RUN with a technically justified limitation.
- No pending work loss, duplicate delivery, premature ACK, stale lease ownership, unsafe retry, or cursor advancement after failed persistence is observed.
- All required runnable tests pass in 3 consecutive complete runs.
- Negative boundary checks pass.
- No live hook/configuration/state change, no external calls, no secrets, no cost.
- Sanitized report is published and read-back verified.

If any mandatory test is NOT_RUN, BLOCKED, or inconclusive, verdict must remain PARTIAL/BLOCKED with exact residuals.

## Explicit non-authorization
P14 does NOT authorize:
- G3 or hook activation.
- Polling, wake, worker, cron, webhook, Actions, or background execution.
- Live GitHub adapter integration or external network calls.
- Reading or writing live hook state.
- Changing installed hook code/configuration/registry.
- Persistent permissions or approvals.
- Production deployment, merge, or any real-money/betting activity.

End state must remain: PAPER €0, installed hook DISABLED, G3 NOT AUTHORIZED.
