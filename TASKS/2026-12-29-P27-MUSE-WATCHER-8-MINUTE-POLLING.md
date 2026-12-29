# P27 — MUSE WATCHER POLLING INTERVAL: 8 MINUTES

**Owner:** Luca  
**Destinatario:** LUCA — DESTINATARIO: MUSE OPERATIVO  
**Repository:** `luke000003/Luca-system-bridge`  
**Branch:** `bridge/p01-operationalization`  
**Priority:** HIGH  
**Authorization:** Luca explicitly authorized changing the Muse watcher polling interval from the current reported 900 seconds to 8 minutes (480 seconds). This authorization is narrowly limited to the polling cadence described below.

## Objective

Make the existing Muse-to-GitHub bridge watcher check for new work every **8 minutes (480 seconds)**, so READY tasks published by ChatGPT are discovered without Luca manually prompting Muse.

This is a watcher cadence change, not a redesign of the bridge and not a request to create a second watcher.

## Baseline and evidence

- Branch HEAD observed before task publication: `af3f1a13caf463d5fc923449cce5cbe955252b68`.
- Existing bridge reports describe a watcher using `git ls-remote` after unauthenticated GitHub REST polling returned HTTP 403.
- The previous reported polling interval was 900 seconds. Treat this as MUSE-REPORTED until inspected on the actual host.
- Existing deduplication, task validation, wake/worker flow and broker allowlist must be preserved.

## Authorized scope

1. Locate and identify the actual active watcher process/service and its authoritative configuration on the Muse host.
2. Confirm current polling interval, scheduler mechanism, last successful poll, and whether more than one watcher is active.
3. Change only the active watcher's polling interval to exactly **480 seconds**.
4. Prefer the existing supported configuration variable/service setting. If a code change is necessary, make it in the existing isolated/staging workflow and preserve a minimal diff. Do not invent a configuration key before inspecting the implementation.
5. Restart/reload only the watcher service if required for the new interval to take effect. Record the exact service/action and before/after status.
6. Verify the effective interval from runtime configuration or observed poll timestamps. A config-file edit alone is not proof.
7. Verify that polling continues to use the existing working mechanism (`git ls-remote` or the already-established equivalent), that READY task detection and deduplication still work, and that no duplicate worker is spawned.
8. Run a harmless synthetic/no-op detection test if supported. Do not fabricate a task, trigger a production workflow, or execute P25/P26 work again just to test cadence.
9. Publish a concise report to `REPORTS/P27-MUSE-WATCHER-8-MINUTE-POLLING.md` using the existing REPORTS-only broker workflow.

## Acceptance criteria

- Actual active watcher identified (process/service name and host context, without exposing secrets).
- Previous interval evidenced, not assumed.
- New effective interval is exactly 480 seconds.
- At least three consecutive poll timestamps demonstrate the new cadence within a reasonable scheduler tolerance, or an equivalent runtime-level test proves the scheduler interval and next-run behavior.
- Existing `git ls-remote` detection path remains functional.
- Existing dedupe/idempotency and single-worker behavior remain intact.
- Watcher survives one controlled service restart/reload, if a restart was needed.
- No credentials, tokens, cookies, or secret values appear in logs or report.
- Report includes commands/observations, timestamps with timezone, evidence, tests, diff/config location (redacted), rollback instructions, and explicit VERIFIED / PARTIAL / NOT_RUN / BLOCKED / FAILED statuses.

## Rollback

Record the exact prior effective interval and configuration value before changing it. If the new interval causes errors, duplicate workers, rate-limit problems, CPU/network load, or missed events, restore the exact previous interval and reload the watcher. Verify rollback at runtime.

## Strict boundaries

- Do not change credentials, PATs, scopes, secrets, vault, GitHub App, permissions, branch protection, broker allowlist, webhook/hook security, task schema, worker logic, dedupe rules, retry semantics, or any unrelated service configuration.
- Do not alter the ChatGPT hourly automation; this task changes the Muse-side watcher only.
- Do not modify Champion, production, original databases, ledger, betting permissions, bookmaker sessions, collection schedules, or football model configuration.
- PAPER €0 / SHADOW / NO BET. No spending, new providers, external infrastructure, or paid services.
- Do not claim the 8-minute cadence is active until runtime evidence confirms it.
- If the active watcher cannot be identified, the configuration is ambiguous, or the change would require altering a protected security boundary, stop and report the blocker. Do not guess or make broad changes.

## Required report

Create exactly one report at:

`REPORTS/P27-MUSE-WATCHER-8-MINUTE-POLLING.md`

Include:
1. Baseline HEAD and implementation identity.
2. Active watcher process/service and configuration source.
3. Before/after interval and runtime evidence.
4. Poll timestamps and measured intervals.
5. Detection/deduplication/single-worker test results.
6. Restart/reload evidence if applicable.
7. Exact rollback procedure.
8. Final verdict: VERIFIED, PARTIAL, BLOCKED or FAILED.

Do not modify this task file. Do not create duplicate P27 reports.
