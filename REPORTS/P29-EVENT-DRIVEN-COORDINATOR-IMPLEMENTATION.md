# REPORT P29 — EVENT-DRIVEN COORDINATOR IMPLEMENTATION

- Verdict: PARTIAL (NOT COMPLETED: essential criteria missing, see below)
- Date: 2026-12-29 Europe/Rome. Owner Luca explicit authorization. PAPER €0 SHADOW NO BET.
- Initial HEAD: e117f0bc0f35e111a5678f4b168cb7a4790828f2; HEAD at publish: e117f0bc0f35e111a5678f4b168cb7a4790828f2

## Implemented (isolated, local)
- workspace/bridge-coordinator/coordinator.py: event processor, checkpoint.json dedupe/idempotency, daily cap 100, kill switch file, append-only coordinator.jsonl log, rollback = remove directory / touch KILL.
- OpenRouter only via existing openrouter_intelligence: registry zero-cost models only, live price verification before call, provider max_price prompt/completion 0, allow_fallbacks=false, no google/*, cost must be exactly 0 or FAILED, cap 100/day. No new credential/account/server/spend. Key read verified HTTP 200, free daily 0/1000 used at check, is_free_tier=false + key limit noted: free-only enforced in code.
- TASKS publication: NOT authorized by existing broker (REPORTS-only, not bypassed). Drafts local only.

## Tests
1. Callback real on watcher lifecycle: NOT_RUN/BLOCKED — environment exposes no callback registration without modifying watcher definition/prompt/script, which P29 prohibits. Coordinator is invoked by the watcher-woken worker per protocol, not by a registered callback. Essential criterion missing.
2. New event: runtime attempted on HEAD e117f0bc — OpenRouter HTTP 429 (free route unavailable), FAILED recorded, no checkpoint consumed, cost €0/no charge evidence, retry not blind.
3. Duplicate SHA: PASS simulated dry-run DUPLICATE_SKIPPED.
4. Restart/checkpoint recovery: PASS simulated (state persisted atomic replace, reloaded).
5. Daily limit: PASS simulated BLOCKED_DAILY_CAP at 100.
6. Non-free model block: PASS runtime guard (paid model rejected before call).
7. Non-zero cost: code-enforced FAILED if cost != 0; live non-zero case NOT_RUN (would require paid call, prohibited).
8. OpenRouter unavailable: VERIFIED runtime 429 handled fail-closed.
9. Kill switch: PASS simulated BLOCKED_KILL_SWITCH.
10. Rollback: documented/tested by KILL file; full removal NOT_RUN (would delete implementation).

## Watcher
Unchanged: bridge-github-task-watch enabled 480s git ls-remote. No second polling loop created. No production/Champion/ledger/schedule/credential changes.

## Residual blocks
- True lifecycle callback requires watcher definition change (prohibited in P29) or platform support UNKNOWN.
- Free OpenRouter route 429 at test time: availability not guaranteed; coordinator fail-closed, event remains unprocessed for later retry by worker.
- Next: Luca decision whether to authorize watcher prompt amendment instructing woken worker to invoke coordinator first (minimal, no interval/script change), or accept worker-protocol invocation.
