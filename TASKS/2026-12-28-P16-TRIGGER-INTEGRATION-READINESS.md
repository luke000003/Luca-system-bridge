# TASK P16 — TRIGGER INTEGRATION READINESS & LEASE FINALIZATION
- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / G2 only / installed hook DISABLED / G3 NOT AUTHORIZED
- Branch: bridge/p01-operationalization
- Parent expected: 92df6f093be965eef2c837fdb8d3792c56896a5b

## Objective
Resolve the final staging gaps and establish, with concrete evidence, whether the actual Muse environment can safely trigger the ChatGPT↔Muse GitHub bridge. Produce a go/no-go readiness assessment and a precise, separately gated G3 proposal. This task does not authorize activation.

## Mandatory governance
- PAPER €0. No purchases, paid providers, new credentials, tokens, cookies, secrets, or personal/production data.
- Installed hook `bridge-github-task-watch` must remain disabled and byte-for-byte unchanged.
- No polling, wake, worker launch, cron, webhook, GitHub Actions, background process, or hook invocation.
- No live GitHub API integration or external network calls. Use existing read-only evidence and synthetic fixtures only.
- No live hook state read/write, registry/configuration changes, permissions, repository visibility, branch protection, or persistent approval changes.
- No changes to main, bridge/setup, Champion, production, ledger, betting systems, databases, or live state.
- All code/tests remain in private isolated staging. Publish only one sanitized Markdown report.
- No merge, deployment, promotion, or G3 decision.
- UNKNOWN after an uncertain operation means stop and report; never blind retry.

## Workstream A — Lease lifecycle
1. Inspect the current private staging runtime and tests.
2. Implement bounded lease renewal only if it can be made race-safe with the existing owner/run ID model.
3. Enforce owner identity, lease generation/fencing token, expiry, and compare-before-renew/release semantics.
4. Prove a stale owner cannot renew, release, deliver, or ACK after expiry and reacquisition by a new owner.
5. Test renewal success, renewal failure, expiry, owner mismatch, clock rollback/forward anomalies, malformed lease, concurrent renew/acquire/release, and stale fencing token.
6. If a safe implementation is not possible under documented POSIX assumptions, do not fake it: retain NOT_IMPLEMENTED and explain the limitation.

## Workstream B — Remaining filesystem faults
1. Add syscall-boundary fault injection for ENOSPC, permission denied, failure before rename, failure after rename before directory fsync, and interrupted rename where safely representable.
2. Preserve last durable state and pending work; never advance cursor/ACK on uncertain persistence.
3. Clearly label injected syscall outcomes as simulated; do not claim physical power-loss guarantees.
4. If exact behavior cannot be represented, report NOT_RUN with technical reason.

## Workstream C — Actual Muse trigger capability audit
Read the actual Muse environment's documented/visible capabilities without changing them:
- Identify the exact trigger mechanism available for a scheduled task or hook.
- Determine whether a hook can poll the public GitHub branch and wake the agent on a new READY task.
- Determine whether the hook can call the agent, or merely run a script.
- Determine whether the agent can publish the report back through the GitHub connector and whether each write still requires approval.
- Determine scheduling cadence, execution limits, persistence, retry behavior, observability, disable/rollback procedure, and failure modes.
- Determine whether the trigger runs under a user session, service identity, or background scheduler.
- Do not infer undocumented capabilities. Cite exact UI labels/documentation or provide sanitized evidence.
- Do not create, enable, execute, schedule, or modify any hook, task, cron, worker, webhook, Actions workflow, permission, or approval.
- If the exact wake path cannot be demonstrated from current read-only evidence, classify it UNKNOWN.

## Workstream D — End-to-end architecture and G3 proposal
Produce a concrete flow with separate states:
1. ChatGPT creates READY task on GitHub.
2. Trigger detects new commit/task.
3. Muse agent wakes and validates task and governance.
4. Muse performs only task-authorized staging work.
5. Muse publishes sanitized report (approval requirements explicit).
6. ChatGPT reads back and verifies report.
7. Luca approves any action requiring explicit authorization.

Identify which transitions are currently VERIFIED, MUSE-REPORTED, SIMULATED, UNKNOWN, or NOT IMPLEMENTED. Identify the minimum permissions required and avoid broad/persistent permissions. Include failure handling, idempotency, lease/fencing, stale-task handling, audit trail, and rollback.

## Test protocol
- Synthetic tests only; no external calls and no live hook execution.
- Run the complete staging suite at least 3 consecutive times with deterministic seeds.
- Record exact commands, test counts, exit codes, seeds, and per-scenario outcomes.
- Include static boundary checks: no secrets, no network writes, no subprocess/background launch, no writes outside staging.
- Separate VERIFIED BY TEST, STATICALLY INSPECTED, MUSE-REPORTED, SIMULATED, NOT_RUN, BLOCKED, UNKNOWN.
- Do not treat documentation review or a mock as proof of a live trigger.
- No hidden assumptions about user approvals or autonomous connector write access.

## Deliverables
1. Updated private staging runtime/tests, exact paths and SHA-256 hashes.
2. One sanitized report: REPORTS/P16-TRIGGER-INTEGRATION-READINESS.md.
3. Lease and filesystem gap closure matrix.
4. Trigger capability evidence matrix, including exact trigger/wake mechanism and approval behavior.
5. End-to-end sequence diagram in text, state-transition table, permissions matrix, failure/rollback plan.
6. A G3 proposal with explicit prerequisites, exact actions that would be enabled, risks, and a separate approval checklist. The proposal is NOT authorization.
7. Publish only the sanitized report in one batch publication; verify read-back, commit SHA, parent SHA, blob SHA, and resulting branch HEAD.

## Completion criteria
P16 may be PASS for readiness assessment only if:
- Lease lifecycle is safely implemented and tested, or a justified fail-closed alternative is documented.
- Remaining filesystem faults are tested or precisely bounded as NOT_RUN.
- Actual Muse trigger/wake capability and connector approval behavior are supported by direct evidence; otherwise UNKNOWN.
- Three consecutive complete staging suite runs pass.
- No live hook/configuration/state change, no external calls, no credentials, no cost, no mutation outside staging.
- Report is published and read-back verified.

Any unknown trigger path means the bridge is NOT READY for G3. A staging PASS does not authorize activation.

## Explicit non-authorization
P16 does NOT authorize:
- G3 or hook activation.
- Polling, wake, worker, cron, webhook, Actions, or background execution.
- Live GitHub adapter integration or external network calls.
- Live hook state read/write or hook invocation.
- Changing installed hook code/configuration/registry.
- Persistent permissions or approvals.
- Production deployment, merge, or any real-money/betting activity.

End state must remain: PAPER €0, installed hook DISABLED, G3 NOT AUTHORIZED.
