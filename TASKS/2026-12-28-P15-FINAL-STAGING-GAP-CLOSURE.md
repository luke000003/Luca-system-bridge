# TASK P15 — FINAL STAGING GAP CLOSURE FOR CHATGPT↔MUSE BRIDGE
- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / G2 only / isolated staging
- Branch: bridge/p01-operationalization
- Parent expected: 945c74cd8a41867bbeda2fa644c3ffb94f3c28d2

## Objective
Close the remaining P14 gaps in the isolated staging bridge runtime so that a separate, explicit G3 decision can later be made on evidence. This task does not itself authorize G3, live connection, polling, hook activation, or external delivery.

The goal is a technically complete staging candidate for the ChatGPT↔Muse GitHub task/report bridge, not an activated bridge.

## Mandatory governance
- PAPER €0. No purchases, paid providers, new credentials, tokens, cookies, secrets, or personal/production data.
- Installed hook remains disabled and byte-for-byte unchanged.
- No polling, wake, worker, cron, webhook, GitHub Actions, background process, or hook invocation.
- No live GitHub API calls or external network calls. Use deterministic synthetic fixtures only.
- No live hook state read/write, registry/configuration changes, permissions, repository visibility, branch protection, or persistent approval changes.
- No changes to main, bridge/setup, Champion, production, ledger, betting systems, databases, or live state.
- All code/tests remain in private isolated staging. Publish only one sanitized Markdown report.
- No merge, deployment, promotion, or G3 decision.
- UNKNOWN after uncertain operation means stop and reconcile by read-back; never blind retry.

## P15 work items

### A. Adapter transport and pagination failures
Implement deterministic adapter-level fixtures for:
- Connect timeout and read timeout.
- DNS resolution failure and connection reset.
- Truncated/missing pagination cursor.
- Inconsistent page counts/metadata.
- Duplicate, overlapping, and repeated pages.
- Retry exhaustion for retryable safe reads.
- No retry for non-retryable responses.
Verify that incomplete enumeration never advances the acknowledged cursor and never drops pending tasks. Keep retries bounded and deterministic. No external calls.

### B. State-store durability fault injection
Extend the state-store test seam to exercise:
- Short/partial write.
- ENOSPC/disk-full.
- Permission denied.
- Failure before rename.
- Failure after rename but before directory fsync.
- Checksum mismatch, truncated JSON, invalid schema/version.
For each case, verify the last durable state and pending work remain recoverable, and ACK/cursor does not advance on uncertain persistence.
Use fault injection at the syscall abstraction boundary. Clearly distinguish simulated syscall behavior from proof of physical filesystem/power-loss semantics. Do not claim real power-loss guarantees from mocks.

### C. Lease lifecycle completion
Implement or explicitly reject, with technical rationale:
- Lease renewal with bounded extension.
- Owner identity and run ID validation.
- Stale owner cannot renew, release, or act after lease expiry and reacquisition by a new owner.
- Renewal failure and clock anomalies fail closed.
- Repeated concurrent contenders with barriers and deterministic seeds.
Prove no interval with two valid owners. If correctness depends on filesystem/platform semantics, document exact assumptions and tests.

### D. End-to-end staging state machine
Use a deterministic fake task source and fake delivery sink to test:
- Chronological task discovery.
- READY/path/governance validation.
- Durable PENDING before delivery.
- DELIVERING recovery and UNKNOWN reconciliation.
- ACK only after delivery confirmation/read-back.
- Duplicate suppression and overflow preservation.
- Blocked task does not silently discard later valid tasks.
- Restart/recovery after every state transition.
No real GitHub writes, no external delivery, no live hook.

### E. Static and filesystem boundary audit
- Inspect staging imports/call graph for network write methods, subprocess/shell, background scheduling, credential access, and paths outside staging.
- Prove tests write only under a temporary staging root.
- Confirm installed hook is not imported or referenced by staging code.
- Do not inspect or mutate live hook state if that would violate the read-only boundary. Use previously reported hash/status only and label it MUSE-REPORTED, not independently verified.
- No secrets or production data in artifacts.

## Required test protocol
- Complete suite at least 3 consecutive runs with deterministic seeds.
- Record exact commands, test counts, exit codes, seeds, per-scenario results, and reproducible failure logs.
- Include test cases for every P15 item.
- Separate VERIFIED BY TEST, STATICALLY INSPECTED, MUSE-REPORTED, NOT_RUN, BLOCKED, UNKNOWN.
- Any test relying on mocks must be labelled as simulated; do not claim physical filesystem or network behavior was proven.
- If any required case cannot be implemented or tested faithfully, state why and retain PARTIAL.

## Deliverables
1. Updated private staging runtime/tests with exact paths and SHA-256 hashes.
2. One sanitized report: REPORTS/P15-FINAL-STAGING-GAP-CLOSURE.md.
3. Gap matrix mapping every P14 NOT_RUN item to P15 evidence or residual.
4. Architecture/data-flow diagram in text, state-transition table, threat boundaries, POSIX assumptions, rollback procedure.
5. Publish only the sanitized report in one batch publication; verify read-back, commit SHA, parent SHA, blob SHA, and resulting branch HEAD.

## Completion criteria
PASS means staging candidate only, and requires:
- All P14 residuals implemented and covered by repeatable tests, or any unavoidable platform limitation explicitly scoped with a safe alternative test and residual-risk statement.
- No dual lease ownership, stale-owner operation, pending loss, duplicate delivery, premature ACK, unsafe retry, or cursor advancement after failed persistence.
- Three consecutive complete suite runs pass.
- Negative boundary checks pass.
- No external calls, live hook access/change, credentials, secrets, cost, or mutation outside staging.
- Sanitized report publication and read-back verified.

If a mandatory behavior remains NOT_RUN, BLOCKED, or UNKNOWN, verdict must remain PARTIAL/BLOCKED.

## Explicit non-authorization
P15 does NOT authorize:
- G3 or hook activation.
- Polling, wake, worker, cron, webhook, Actions, or background execution.
- Live GitHub adapter integration or external network calls.
- Live hook state read/write or hook invocation.
- Changing installed hook code/configuration/registry.
- Persistent permissions or approvals.
- Production deployment, merge, or any real-money/betting activity.

End state must remain: PAPER €0, installed hook DISABLED, G3 NOT AUTHORIZED.
