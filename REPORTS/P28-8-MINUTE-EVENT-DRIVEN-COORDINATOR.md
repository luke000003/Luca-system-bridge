# P28 — 8-MINUTE EVENT-DRIVEN COORDINATOR

**Verdict:** PARTIAL
**Phase 1 (read-only feasibility):** VERIFIED
**Phase 2 (implementation/deployment):** BLOCKED_NOT_AUTHORIZED
**Task commit:** `f8f4d057d12492739233fb66bb38d85e143e12f3`
**Baseline HEAD in task:** `1151bb9ffa4184e05545237130e50440be370279`
**Cost:** EUR 0
**PAPER / betting / production:** unchanged, PAPER EUR 0

## P27 superseded

- P28 supersedes P27 in full. P27's watcher-configuration change was NOT executed.
- The existing Muse watcher interval was left unchanged. No scheduler, service, hook definition, or hook script was modified or restarted for P28.
- This report is the only P28 publication. No duplicate report was created.

## Watcher runtime evidence (VERIFIED)

- Hook definition: `~/hooks/definitions/bridge-github-task-watch.json`
  - `id`: `bridge-github-task-watch`
  - `enabled`: `true`
  - `poll_interval_secs`: `480` (8 minutes)
  - `script_timeout_secs`: `600`
- Hook script: `~/hooks/scripts/bridge-github-task-watch.sh`
  - Resolves HEAD with `git ls-remote https://github.com/luke000003/Luca-system-bridge.git refs/heads/bridge/p01-operationalization` (no GitHub REST polling in the watcher script).
  - Persists `last_seen_sha` in hook state.
  - Same HEAD: `silent "no_change"`.
  - New HEAD: updates state (unless dry-run) and wakes one worker with `new_bridge_commit` and the new SHA.
  - Fetch failure: `silent "fetch_failed"`, no wake.
- Current HEAD verified before this report: `f8f4d057d12492739233fb66bb38d85e143e12f3`, message `P28: supersede P27 and design event-driven 8-minute coordinator`.
- Lifecycle today: poll (480s) -> detect new HEAD -> wake worker -> worker reads task via GitHub connector -> governance validation -> execute authorized scope only -> publish `REPORTS/*.md` via REPORTS-only broker -> read-back.
- No second polling loop and no existing local coordinator process were found in `~/hooks/definitions/` (only `bridge-github-task-watch`, `m005-backup-stability`, `muse-maintenance-standing-hash`).

## OpenRouter feasibility (VERIFIED reads, no secret disclosed)

- Connector present: `custom.openrouter`, helper `~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py`, registered host `openrouter.ai` only, credential held in Secure Vault / surrogate flow. No credential was printed, copied, or transmitted in this report.
- Harmless reads executed 2026-12-29: `key`, `credits`, `models`. No chat completion was sent for P28.
- Key status: HTTP 200. `free_model_daily_requests`: used `0`, limit `1000`, remaining `1000`.
- Important qualification: `is_free_tier` is `false`, key limit is USD `0.2`, usage USD `0`. A paid route therefore exists on the same key in principle; free-only operation is NOT automatic and must be enforced in code (see caps below). A declared balance/quota does not authorize paid use.
- Model catalog read: 460 models total, 18 zero prompt/completion-price entries at read time, including registry candidates `z-ai/glm-5.3:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `recursive/flint-v1.1:free`, `openrouter/free`. Catalog presence is not live qualification: no P28 chat call was made, so live model availability/latency for a coordinator remains NOT_RUN in this mission. Prior local state recorded OpenRouter shadow as not enabled for production decisions and earlier free-model failures (404/429 class); that history is MUSE-REPORTED from local memory, not re-proven here.
- Existing reusable local component: `~/workspace/scommesse-luca/openrouter_intelligence.py`
  - SHADOW only; deterministic engine authoritative; AI never changes probabilities/EV/identity/eligibility.
  - Explicit zero-cost registry only, no `google/*` models.
  - Live zero-price recheck before use, `provider.max_price = {prompt: 0, completion: 0}`, `allow_fallbacks: false`.
  - Local daily cap default `MAX_DAILY = 100` (below the 1,000/day free-request ceiling).
  - Input-hash cache/idempotency, hash-chained local log, response marked FAILED if HTTP != 200 or reported cost is not exactly 0.
  - This component is suitable as a design reference / shadow reviewer, not as an autonomous task publisher.

## ChatGPT native automation external trigger

- Status: UNKNOWN / unsupported through verified documented interfaces available locally.
- No documented webhook/trigger endpoint for ChatGPT Automations was found in the local bridge, hook, or connector configuration.
- No undocumented/private endpoint was probed, per P28 and governance.
- Therefore an 8-minute cycle cannot honestly be labelled "the ChatGPT app/session running every 8 minutes". At most, a future authorized implementation would be an external API-based coordinator on the Muse host, distinct from ChatGPT app automation and distinct from the Muse watcher.

## Architecture design (PROPOSED, not deployed)

```text
Existing Muse watcher (480s, unchanged)
  git ls-remote HEAD
        |
        +-- same SHA --> silent no_change (no coordinator run)
        |
        +-- new SHA --> wake worker (existing lifecycle)
                              |
                              v
                    Governance + dedupe gate
                    key = sha256("bridge:" + HEAD_SHA)
                    checkpoint: last_processed_sha, task_id, status
                              |
                    duplicate --> DUPLICATE_SKIPPED
                              |
                    new relevant event
                              v
                    [FUTURE, requires explicit Luca authorization]
                    External API coordinator callback (single run)
                    - minimum non-secret task/report context only
                    - OpenRouter free registry only, max_price=0
                    - allow_fallbacks=false, no paid fallback
                    - cap: 1 call/cycle, <=100 calls/day local hard cap
                    - output: review + draft next safe task only
                              |
                              v
                    Human/governance gate before any TASKS publication
                    REPORTS publication only via existing broker today
```

Design rules:
- Reuse the existing watcher; add no duplicate scheduler, watcher, or polling loop.
- Trigger only on a new relevant HEAD/task/report; persisted checkpoint + idempotency key across restart.
- Send only minimum non-secret repository context. Never send tokens, credentials, bookmaker sessions, personal secrets, DB/ledger contents, or unrelated files.
- Coordinator output is advisory/shadow: distinguish VERIFIED / MUSE-REPORTED / PARTIAL / UNKNOWN / NOT_RUN / BLOCKED / FAILED; it must not modify Champion, production, original DBs, ledger, protected records, betting permissions, bookmaker sessions, collection schedules, credentials, watcher security, or broker allowlists.
- Store only minimal non-secret metadata: last processed commit/task IDs, timestamps, status, model identifier, call/token usage. No raw secrets, no unnecessary full payloads.
- Fail closed on API error, quota exhaustion, repeated failures, or uncertain write outcome; preserve the existing watcher. UNKNOWN write outcome: read-back before any retry, never blind retry.

## Why Phase 2 is BLOCKED_NOT_AUTHORIZED in this run

Phase 1 confirms a credential exists and a free-request allowance is reported, but implementation would still require all of the following, which are outside the authorization boundary recorded for this bridge:

1. Deployment / persistent-state change: modifying the watcher script or hook to invoke a coordinator callback, or adding a persistent coordinator process. Recorded governance: no deployment, watcher-frequency/security change, credential/permission change, branch-protection change, or allowlist widening without Luca's separate explicit authorization.
2. External API coordinator activation: sending repository context to OpenRouter as an autonomous review/next-task agent is a new operational use beyond the existing shadow-only intelligence component. Live free-model qualification for this role is NOT_RUN.
3. Task publication: the existing broker is REPORTS-only by construction (`^REPORTS/[A-Za-z0-9][A-Za-z0-9._-]*\.md$` in `~/workspace/bridge-broker-staging/broker.py`). It cannot publish `TASKS/*.md`. Widening the allowlist is explicitly forbidden without separate authorization; using another write path to bypass the broker would violate least-privilege governance.
4. Human approval gates remain required for spending, external services, credentials, production promotion, data deletion, and irreversible/security-sensitive operations. None were bypassed.

Result: STOP after Phase 1 + design, exactly as P28 instructs when an authorization boundary is unclear. No coordinator was deployed, no OpenRouter chat call was made, no TASKS file was published by Muse, and the watcher was not touched.

## Tests and failure behavior

- VERIFIED: watcher definition interval `480` seconds, enabled, script lifecycle as above.
- VERIFIED: HEAD before report `f8f4d057d12492739233fb66bb38d85e143e12f3`; TASKS listing contains P28 and no P28 report existed before this publication.
- VERIFIED: OpenRouter `key`/`credits`/`models` reads HTTP 200; free daily requests `0/1000` used; no secret in output or report.
- Dry-run idempotency simulation only (`/tmp`, no network, no watcher change):
  - first `f8f4d057...` -> `COORDINATOR_RUN_ONCE`
  - replay same SHA -> `DUPLICATE_SKIPPED`, runs still `1`
  - different SHA -> `COORDINATOR_RUN_ONCE`
  - simulated caps: `cap_day_local=100`, `cap_cycle=1`, `paid_fallback=false`, `max_price=0`
- NOT_RUN: live OpenRouter chat completion, coordinator callback in the real watcher, restart recovery of a deployed coordinator, ChatGPT external trigger.
- Failure behavior by design: API/quota/uncertain-write failure -> fail closed, watcher preserved, checkpoint not advanced past an unconfirmed outcome, read-back before retry.

## Zero-cost route and caps (design, if later authorized)

- Route: OpenRouter explicit `:free` / `openrouter/free` registry only, live zero-price recheck, `max_price` prompt/completion `0`, `allow_fallbacks=false`, no paid fallback, no `google/*`.
- Caps: maximum 1 coordinator call per 8-minute cycle and only on a new relevant event; local hard cap 100 calls/day (conservative, below the reported 1,000 free requests/day; stop well before exhaustion, reserve preserved).
- Cost evidence for P28 itself: EUR 0. No chat call, no paid route, no new service/account, no spending.
- Any response with non-zero reported cost, non-200 status, or model outside the verified zero-price registry must be FAILED and must not drive action.

## Kill switch and rollback

- Current state: nothing deployed, so no rollback is needed; watcher and broker are byte-unchanged by P28.
- Required design before any future deployment:
  - Kill switch: a single local disable flag checked before every coordinator call, plus the existing ability to disable the hook definition; disabling the coordinator must never disable or alter the 480s watcher detection itself unless Luca separately authorizes that.
  - Rollback: remove the callback invocation, restore the prior hook script from backup/hash, delete/ignore coordinator checkpoint metadata, keep REPORTS history intact. No DB/ledger/Champion rollback is involved because the coordinator must never write there.
  - On kill-switch activation, quota exhaustion, or repeated failure: coordinator stops, watcher continues in its current report-only lifecycle.

## Explicit distinction

- Muse watcher: existing 480-second `git ls-remote` poll + worker wake. Verified, unchanged.
- External API coordinator: proposed OpenRouter-based reviewer on the Muse host. Designed only, BLOCKED_NOT_AUTHORIZED for deployment in this run.
- ChatGPT app automation: hourly-or-less-frequent native scheduling per P28; no verified external 8-minute trigger. This is NOT the ChatGPT app itself executing every 8 minutes.

## Next safe step (requires Luca decision)

Authorize or reject, explicitly and separately: (a) deploying a coordinator callback in the existing watcher lifecycle, (b) OpenRouter free-only shadow review of bridge task/report context with the caps above, and (c) any TASKS-publication path beyond the current REPORTS-only broker. Until then, the bridge remains watcher -> worker -> REPORTS-only broker, PAPER EUR 0.
