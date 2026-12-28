# TASK P12 — Reliability & Fail-Safe Validation

- State: READY
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-28 (Europe/Rome)
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Mode: PAPER €0 / SHADOW / G2 VALIDATION ONLY
- Authorization: manual execution of this task only.
- Hook: MUST REMAIN DISABLED.
- G3: NOT AUTHORIZED.

## Objective

Close the remaining reliability gaps identified by P10/P11 before any separate decision about activation. Validate the hardened bridge implementation in an isolated test environment. This task does not authorize activation, polling, wake, task execution, or changes to the installed hook.

## Required work

1. Read P10, P11 and this task from GitHub. Record exact commit/path/blob references and verify the current branch HEAD.
2. Inspect the complete hardened helper and test harness in the private Muse workspace. Record exact paths, SHA-256 values, and relevant function-level behavior. Do not publish private source code.
3. Build or use an isolated temporary test workspace with synthetic repository history and synthetic state only. Prove:
   - two concurrent pollers cannot claim/deliver the same task twice;
   - lease acquisition is atomic or otherwise race-safe;
   - lease expiry and recovery do not lose pending work;
   - crash at every transition (DISCOVERED, PENDING, DELIVERING, ACKNOWLEDGED, BLOCKED, FAILED) recovers deterministically;
   - pending state is durable before delivery;
   - ACK is written only after successful delivery/read-back confirmation;
   - UNKNOWN after a write is reconciled by read-back, never by blind retry;
   - duplicate commit/task delivery is idempotent;
   - chronological ordering and overflow queueing do not drop commits;
   - malformed, stale, deleted, renamed, non-READY, or policy-violating tasks fail closed.
4. Test API adapter behavior with deterministic local fixtures for HTTP 403/rate-limit, 429, 5xx, timeout, malformed JSON, truncated pagination, duplicate pages, and transient recovery. Do not stress GitHub or intentionally exhaust rate limits.
5. Test state corruption, partial writes, disk-full/write failure, process termination, restart, and lock contention using synthetic files only. Verify fail-closed behavior and preservation of pending work.
6. Verify all retry policies are bounded and distinguish safe reads from uncertain writes. UNKNOWN write outcome must stop automatic retries until read-back reconciliation.
7. Run the complete synthetic suite repeatedly (at least 3 consecutive runs) and report commands, exit codes, test counts, and per-scenario outcomes. Include deterministic seeds where applicable.
8. Inspect the installed hook configuration and registry only to confirm current status; do not execute the hook. It must remain enabled=false, unchanged hash, unchanged schedule/registry, and no live state file created or modified.
9. Confirm no secrets, credentials, cookies, personal data, production data, or raw betting data are present in test artifacts or report.
10. Publish one sanitized report only. No code deployment or modification of installed hook.

## Strict boundaries

- Do NOT enable, install, replace, execute, schedule, daemonize, or poll the hook.
- Do NOT wake a worker or execute any task discovered in GitHub.
- Do NOT read or mutate live hook state files; only verify their absence/status through the existing safe registry inspection.
- Do NOT change repository settings, visibility, permissions, branch protection, persistent Allow, credentials, or integrations.
- Do NOT modify main, bridge/setup, Champion, production, ledger, or betting systems.
- Do NOT merge, deploy, publish executable code, spend money, or add providers.
- Do NOT interpret READY as authorization beyond this task.
- If a test or observation is ambiguous, mark UNKNOWN/BLOCKED and stop. Never retry an uncertain write blindly.

## Required report

Publish exactly one file:
REPORTS/P12-RELIABILITY-AND-FAILSAFE-VALIDATION.md

Report must include:
- Verdict PASS / PARTIAL / BLOCKED / FAILED for this validation scope.
- Exact task/report commit, parent, blob, branch HEAD.
- Private helper/test paths and SHA-256 values (Muse-reported).
- Test environment isolation proof and synthetic-only state paths.
- Concurrency/lease/race test matrix.
- Crash-point/restart/replay/ACK test matrix.
- API error/pagination fixture matrix.
- Retry and UNKNOWN-write reconciliation behavior.
- Three consecutive full-suite runs with commands, exit codes, counts and outcomes.
- Hook status/hash/registry before-after and proof no live state mutation.
- Security scan summary.
- NOT_RUN items, limitations, and residual risks.
- Publication commit, parent, blob, and read-back result.

## Completion criteria

PASS only if all required isolated reliability tests pass, three full-suite runs are reproducible, pending work is never lost, duplicate delivery is prevented, ACK ordering is proven, and no live hook/configuration/state is changed. Otherwise report PARTIAL/BLOCKED with exact evidence and remaining gaps.

PAPER €0. G2 VALIDATION ONLY. Hook DISABLED. G3 NOT AUTHORIZED.
