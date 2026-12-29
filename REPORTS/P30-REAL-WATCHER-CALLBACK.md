# REPORT P30 — REAL WATCHER CALLBACK

- Date: 2026-12-29 Europe/Rome, authorization Luca P30 explicit
- Verdict: PARTIAL (callback wired via watcher worker prompt, mock/dry adapter; real LLM blocked; next real wake is live proof)
- HEAD at start: be08a971c75c0ff45a5076ae0f35775dd1324ee8
- Watcher: bridge-github-task-watch enabled, interval 480s VERIFIED unchanged, script_changed=false on every update, script sha256 eee5a5474002816c06d878842fcfedbe033bfb1c244c896ab88fe9117580a99e unchanged, git ls-remote/last_seen_sha untouched
- Previous prompt saved locally for exact rollback, sha256 f368adf205b08ec04b8dd3b25298572e384a8c112d4261067c961e4bb0e095b1
- Diff: only added CALLBACK COORDINATORE P29/P30 paragraph instructing worker to invoke coordinator.py <SHA> repo/branch --dry once per new SHA, error non-blocking; rest identical
- Real callback test 2026-12-29T07:08:00Z on HEAD be08a971c75c0ff45a5076ae0f35775dd1324ee8: DRY_RUN once, second invocation DUPLICATE_SKIPPED, log appended
- Isolated tests: new SHA DRY_RUN, duplicate DUPLICATE_SKIPPED, kill switch BLOCKED_KILL_SWITCH then resume DRY_RUN, checkpoint persisted across process restarts
- Rollback test: prompt restored exactly to previous (update accepted, interval 480, script_changed=false), then P30 prompt reapplied and verified; watcher dry-run silent no_change on current HEAD, would_wake=false
- OpenRouter: P29 HTTP 429 recorded in coordinator log 2026-12-29T06:56:51Z, cost null/€0 spent; no real LLM call in P30, no paid fallback, max_price=0, allow_fallbacks=false, 1/cycle, 100/day gates retained in coordinator/prompt
- Limits: callback executes in watcher-woken worker, not in polling script (script unchanged per authorization); live wake proof pending next new commit; LLM review BLOCKED until free availability + €0 cost positively verified
- PAPER €0 SHADOW NO BET, production/Champion/ledger/broker untouched
