# REPORT P32 — COORDINATOR PARSER & LIVE HANDOFF

- Date: 2026-12-29 Europe/Rome. Verdict: PARTIAL (parser+live coordinator VERIFIED; next real watcher wake with live callback is the remaining proof, this report commit itself will trigger it)
- HEAD at start: 00c736da9da8cc71001a1fa8ee4e7f1393f6fb78; HEAD at publish: 00c736da9da8cc71001a1fa8ee4e7f1393f6fb78
- PAPER €0 SHADOW NO BET. Watcher 480s unchanged, script_changed=false, git ls-remote/last_seen_sha untouched. No P33.

## Root cause VERIFIED
P31 reviews HTTP 200 cost 0 but status FAILED: reasoning route recursive/flint-v1.1:free returned finish_reason=length, message.content=None (reasoning consumed max_tokens=500, later 2000). Old parser json.loads(None) raised, response stored as error string, coordinator still marked REVIEWED.

## Fix
- New bridge-coordinator/parser.py: deterministic fail-closed parser, contract status/summary/verified_facts/reported_facts/blockers/recommended_next_step/requires_luca_approval/model/cost_usd/request_id; model/cost/request_id authoritative from envelope; markdown fences, content parts, empty/truncated/invalid/incomplete/cost!=0/unknown cost/HTTP error => PARSE_FAILED, no state promotion in coordinator.
- openrouter_intelligence: contract json_schema, max_tokens 2000, reasoning exclude, registry reordered non-reasoning liquid/lfm-3-1.7b:free first, max_price prompt/completion=0, allow_fallbacks=false, 429 rotation/cooldown kept, cap 100/day.
- Watcher prompt: coordinator callback now live (removed --dry, free €0 verified P31/P32); interval/script/scheduler unchanged.

## Tests
Offline parser 10/10 PASS: valid, markdown, empty, None+length, truncated, incomplete schema, 429, 500, cost nonzero, cost unknown. Duplicate event DUPLICATE_SKIPPED PASS. Kill switch/daily cap previously tested P29, checkpoint persistent.
Live synthetic call 1: openrouter/free 429 rotated to recursive, truncated length => PARSE_FAILED fail-closed, cost 0, no processed promotion. Live synthetic call 2 after registry fix: liquid/lfm-3-1.7b:free HTTP 200, schema complete AI_OBSERVATION, cost_usd 0, request gen-1798529184-4kLmipqUwUePZiraJLFp, checkpoint/log correct. Disclosed: 2 live synthetic events instead of 1 because first reproduced truncation.

## Limits / rollback
Free route availability varies; 429 rotation+cooldown, never paid fallback. Rollback: restore previous watcher prompt (p30/new_prompt.txt), coordinator KILL file, revert parser integration files from local backups. Next real wake (this report commit) must show coordinator live invocation once + dedupe; until observed, live handoff PARTIAL not VERIFIED.
