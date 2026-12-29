# P28 — 8-MINUTE EVENT-DRIVEN COORDINATOR (CORRECT P27)

**Owner:** Luca  
**Destinatario:** LUCA — DESTINATARIO: MUSE OPERATIVO  
**Repository:** luke000003/Luca-system-bridge  
**Branch:** bridge/p01-operationalization  
**Priority:** HIGH  
**Baseline HEAD:** `1151bb9ffa4184e05545237130e50440be370279`

## Correction / precedence

Luca has clarified that the Muse watcher is ALREADY configured to poll every 8 minutes. Do NOT change its polling interval, scheduler, service, or restart it for this mission.

P27 was created from a misunderstanding: it incorrectly asked Muse to change its watcher from 15 minutes to 8 minutes. **P28 supersedes P27 in full.** Do not execute P27's watcher-configuration change. Preserve the existing 8-minute watcher configuration.

The unresolved issue is ChatGPT's own scheduled automation: the ChatGPT Automations service explicitly rejects recurring minute-based schedules and supports hourly or less frequent schedules. An 8-minute ChatGPT automation cannot be created through that service.

## Objective

Design and, if all acceptance and safety gates are met, implement a no-cost event-driven coordinator on the existing Muse host/bridge so that every existing 8-minute watcher cycle can trigger the next review/coordination step without waiting for ChatGPT's hourly scheduler.

This must be labelled honestly as an **external API-based coordinator**, not as the ChatGPT application/session running every 8 minutes. It may use the already-configured OpenRouter free-tier credential/model only if present and verifiable locally. Luca has previously declared an OpenRouter free quota of 1,000 calls/day; verify the actual available configuration and limits rather than assuming it is active.

## Phase 1 — Read-only feasibility (mandatory first)

1. Identify the actual existing 8-minute watcher implementation and verify its current interval from runtime evidence. Do not change it.
2. Identify the current watcher event lifecycle: poll -> detect new HEAD/task/report -> validate/dedupe -> wake worker -> publish report.
3. Identify whether the existing Muse host already has an OpenRouter API credential configured in its secret store/environment. Do not print, copy, transmit, or expose the credential. Do not create or rotate credentials.
4. Identify any existing local coordinator/agent process that could be reused. Avoid creating a second polling loop.
5. Establish whether the watcher can invoke a local coordinator callback after a new relevant event, or at each 8-minute cycle with an idempotent checkpoint.
6. Determine whether ChatGPT's own automation can be externally triggered. Do not assume a webhook or trigger endpoint exists; verify only through supported/documented interfaces. Do not attempt undocumented/private endpoints.
7. Report feasibility, architecture, limits, and exact missing prerequisites before implementation if any authorization boundary is unclear.

## Phase 2 — Implementation, only if Phase 1 confirms safe existing resources

If the existing host already has a usable OpenRouter free-tier credential and a permitted local execution path:

1. Reuse the current watcher process and invoke a local coordinator callback. Do not add a duplicate scheduler or duplicate watcher.
2. Trigger the coordinator only on a new relevant task/report/HEAD, or use a persisted checkpoint to avoid reprocessing unchanged state. Keep idempotency across restart.
3. Use only a free model/provider route confirmed to be available. Enforce a hard per-day request cap no higher than the declared 1,000 calls/day and a conservative per-cycle cap. No fallback to paid models/routes.
4. Send only the minimum non-secret repository task/report context. Never send tokens, credentials, bookmaker sessions, personal secrets, or unrelated files.
5. Apply the same governance and validation rules already defined in the Luca–Muse Autopilot prompt: review reports, distinguish VERIFIED/MUSE-REPORTED/PARTIAL/UNKNOWN/NOT_RUN/BLOCKED/FAILED, and recommend or draft the next safe task.
6. Do not allow the API agent to modify Champion, production, original DBs, ledger, protected records, betting permissions, bookmaker sessions, collection schedules, credentials, watcher security, or broker allowlists.
7. Task publication remains REPORTS/TASKS-only through the existing authorized GitHub connector/broker. Never widen permissions.
8. Keep human approval gates for spending, external services, credentials, production promotion, data deletion, or other irreversible/security-sensitive operations.
9. Store only minimal non-secret run metadata, last processed commit/task IDs, timestamps, status, model identifier, and token/call usage. No raw secrets or full unnecessary payloads.
10. Add kill switch and rollback. On API error, quota exhaustion, repeated failures, or uncertain write outcome, fail closed and preserve the existing watcher.

If OpenRouter credential is absent, unavailable, or not demonstrably free, STOP after Phase 1 and report the blocker. Do not ask Luca to paste a key into GitHub/chat and do not create a paid account/service.

## Acceptance criteria

- Existing Muse watcher interval remains unchanged and is runtime-verified as 480 seconds.
- Architecture clearly distinguishes Muse watcher from external API coordinator and from ChatGPT app automation.
- No second polling loop or duplicate worker.
- New relevant bridge events can trigger one idempotent coordinator run.
- Duplicate event/restart tests do not create duplicate work.
- Free-only route and hard usage caps are enforced if implementation is feasible.
- No secrets appear in source, logs, reports, commits, or API payloads.
- No production/Champion/DB/ledger/betting/credential/security-boundary changes.
- Report states what is VERIFIED, MUSE-REPORTED, PARTIAL, NOT_RUN, BLOCKED, or FAILED.
- Include test evidence, cost evidence (must be €0), usage cap, kill switch, rollback, and operational limitations.

## Required report

Publish exactly one report:
`REPORTS/P28-8-MINUTE-EVENT-DRIVEN-COORDINATOR.md`

The report must include:
- P27 superseded and watcher interval left unchanged.
- Actual watcher runtime evidence.
- Feasibility and whether OpenRouter is already configured (yes/no/unknown; never disclose credential).
- Architecture diagram/sequence.
- Whether ChatGPT's native automation can be triggered externally (verified/documented or unsupported/unknown).
- Implementation changes and commit hashes, if any.
- Tests and failure behavior.
- Confirmed zero-cost route and request caps, or blocker.
- Kill switch and rollback.
- Explicit distinction: this is not the ChatGPT app itself executing every 8 minutes.

Do not create a new watcher interval task. Do not change ChatGPT's hourly automation. Do not create duplicate reports.
