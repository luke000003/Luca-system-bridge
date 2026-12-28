# TASK P13 — STAGING RUNTIME IMPLEMENTATION
- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / G2 only / isolated staging
- Branch: bridge/p01-operationalization
- Parent expected: 6fd80719a3adc759b37c29eaca5a3354db958859

## Objective
Build and validate, in an isolated private staging workspace, the missing runtime components identified by P12:
1. GitHub API read adapter with bounded pagination and explicit error classification.
2. Atomic single-worker lease / concurrency control.
3. Durable state-store with atomic writes and recovery.
4. Crash recovery across every state transition.
5. Fault-injection and repeatable end-to-end staging tests.

This task does NOT authorize activation or modification of the installed hook.

## Mandatory governance
- PAPER €0. No purchases, paid providers, new credentials, secrets, tokens, cookies, or personal/production data.
- Do not enable, execute, schedule, or modify the installed hook. It must remain disabled and byte-for-byte unchanged.
- No polling, wake, worker launch, cron, webhook, GitHub Actions, or background process.
- No changes to hook registry, permissions, repository visibility, branch protection, or persistent approvals.
- Do not modify main, bridge/setup, Champion, production, ledger, betting systems, databases, or live state.
- Do not publish executable code or private implementation files to the public repository. Publish only one sanitized Markdown report.
- No merge, deployment, promotion, or G3 decision.
- If any state is ambiguous, stop and report UNKNOWN; never blindly retry an uncertain write.

## Implementation requirements — isolated staging only

### A. GitHub API read adapter
Implement a narrow read-only adapter for the public task branch:
- Fetch branch HEAD and commit metadata.
- Enumerate commits chronologically from a supplied acknowledged SHA to HEAD.
- Paginate safely; detect repeated pages, missing cursors, truncated/inconsistent results, and maximum-page/commit bounds.
- Classify 403, 429, 5xx, timeout, malformed JSON, missing fields, and transport failures distinctly.
- Bounded retries for safe reads only, with backoff and explicit terminal status.
- Never write to GitHub from this adapter.
- Never interpret commit message text alone as task authorization.
- Validate task path, file status, exact READY field, task identity, and governance before a task can be classified as eligible.
- Preserve undispatched tasks on overflow; never silently drop or skip them.

### B. Atomic lease / concurrency
Implement a staging-only single-worker lease:
- Atomic acquisition with exclusive creation or an equivalent race-safe primitive.
- Lease owner/run ID, creation time, expiry, and bounded renewal.
- Reject a second concurrent worker.
- Recover expired leases safely without deleting another active worker's lease.
- Use process-safe locking; document platform/filesystem assumptions.
- Test simultaneous contenders with barriers and repeated stress runs.
- Fail closed on corrupt, ambiguous, or partially written lease data.

### C. Durable state-store
Implement staging-only persistent state:
- Atomic temp-write, flush/fsync, rename, and directory sync where supported.
- Versioned schema, validation, checksums or equivalent corruption detection.
- Preserve pending work across restart.
- Handle partial write, corrupt state, permission error, disk-full/write failure, and interrupted rename.
- Never advance acknowledged cursor before durable task outcome and required read-back.
- Provide safe recovery/repair that does not discard pending tasks.
- Record state transitions and idempotency keys.

### D. State machine and crash recovery
Exercise crash/restart at every transition:
DISCOVERED, PENDING, DELIVERING, ACKNOWLEDGED, BLOCKED, FAILED.
- ACK before successful delivery/read-back must be rejected.
- UNKNOWN after an uncertain write must be reconciled by read-back; no blind retry.
- Duplicate task+commit must not create duplicate delivery.
- Deleted, renamed, missing, stale, malformed, non-READY, or policy-violating tasks must be BLOCKED or ignored according to explicit documented rules.
- A blocked item must not prevent unrelated valid tasks from being safely discovered, while preserving chronological ordering and auditability.

### E. Tests and evidence
- Use synthetic fixtures only; no live hook invocation and no GitHub write/stress tests.
- Include concurrent poller races, lease expiry, crash at every transition, state corruption, partial writes, disk-full simulation, API error fixtures, pagination boundaries, duplicate/repeated pages, overflow, replay, and UNKNOWN reconciliation.
- Run the complete suite at least 3 consecutive times with deterministic seeds; record exact commands, test counts, exit codes, and per-scenario results.
- Include negative tests proving no network writes, no subprocess/background launch, no secret access, and no mutation outside the temporary staging directory.
- Include a test that confirms the installed hook remains untouched and disabled without executing it; if this cannot be inspected safely, report NOT VERIFIED.
- Do not label designs, mocks, or unimplemented scenarios PASS.

## Deliverables
1. Private staging implementation and tests, with exact paths and SHA-256 hashes in the report.
2. Sanitized report: REPORTS/P13-STAGING-RUNTIME-IMPLEMENTATION.md.
3. Report must distinguish VERIFIED BY TEST, MUSE-REPORTED, NOT_RUN, BLOCKED, and UNKNOWN.
4. Include architecture, threat boundaries, platform assumptions, test matrix, three complete run summaries, residual risks, and rollback/removal procedure for staging artifacts.
5. Publish only the sanitized report in one batch publication. Verify read-back, commit SHA, parent SHA, blob SHA, and resulting branch HEAD.

## Completion criteria
Verdict PASS for staging implementation only requires:
- Adapter, lease, state-store, and complete crash recovery implemented (not merely designed).
- All required synthetic/fault-injection tests pass in 3 consecutive full runs.
- No lost pending task, duplicate delivery, premature ACK, or unsafe retry.
- No mutation outside isolated staging, no live hook execution/change, no credentials/secrets, no cost.
- Sanitized report published and read-back verified.

Any missing requirement means PARTIAL or BLOCKED with exact gaps.

## Explicit non-authorization
P13 does NOT authorize:
- G3 or any hook activation.
- Enabling polling, wake, cron, worker, webhook, Actions, or background execution.
- Reading or writing live hook state.
- Changing installed hook code/configuration/registry.
- Persistent permissions or approvals.
- Production deployment, merge, or any real-money/betting activity.

End state must remain: PAPER €0, installed hook DISABLED, G3 NOT AUTHORIZED.
