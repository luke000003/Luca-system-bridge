# P29 — Jetpost Watcher Staging Integration

Date: 2026-12-29. Mode: ISOLATED STAGING / PAPER €0 / SHADOW / NO BET.
Note: this P29 (Jetpost) is distinct from the earlier P29 coordinator mission.

## Classification: PARTIAL (IMPLEMENTED + TESTED in staging; RUNTIME_VERIFIED = BLOCKED)

## Architecture before
- Watcher `bridge-github-task-watch`, 480s, script `~/hooks/scripts/bridge-github-task-watch.sh`
  (SHA256 eee5a5474002816c06d878842fcfedbe033bfb1c244c896ab88fe9117580a99e).
- Source: GitHub only, `git ls-remote .../Luca-system-bridge.git refs/heads/bridge/p01-operationalization`,
  dedupe via `last_seen_sha`, wake `new_bridge_commit`.
- Jetpost: no polling, no checkpoint, no log. Audit verdict FAILED (manual signal only).

## Official Jetpost interface (verified)
- Jetpost Docs (jetpost.com/docs, updated 2026-12-21): official MCP server
  `https://www.jetpost.com/mcp`, tools include `search_notes`, `get_note`, `list_activity`.
- Auth: OAuth 2.1 with PKCE, browser sign-in with Google/email, **no API key**.
  The AI app/connector holds the sign-in.
- Live unauthenticated probe 2026-12-29: `POST /mcp initialize` -> HTTP 401
  `{"code":-32000,"message":"missing authorization header"}`.
- Hook polling scripts run without secrets or connector credentials, so the existing
  watcher script cannot call the MCP endpoint today. Live integration requires a new
  connector-held OAuth authorization for Jetpost (Luca decision), which this mission
  explicitly forbids creating ("nessuna nuova credenziale", stop and document if required).
- No private/undocumented endpoints used. Browser session (tomcrafter.tt) is interactive
  only and cannot be polled by a hook script.

## Staging implementation
- `workspace/jetpost-watcher-staging/jetpost_watcher.py`
  SHA256 f0bc24528e814172dafdf5c02c045777fbc940e1f31628c3b31df85171155a52
- Adapter interface (mock in staging; MCP adapter slot for authorized connector),
  unique note ID, persistent checkpoint `checkpoint.json` (seen IDs),
  append-only `events.jsonl` log with published/detected timestamps and latency,
  duplicate_skipped events, fetch_failed handling without loss or duplication.
- Production watcher, scheduler, interval 480s, credentials, repo: untouched.

## Tests (staging, executed 2026-12-29)
- A Detection (mock note, latency 100s < 480s): PASS (simulated, not runtime)
- B Deduplication (2 extra cycles + restart checkpoint): PASS
- C GitHub regression (real read-only ls-remote, HEAD 3a7a3d0c716af50cdeddea50a2c7d0c0f623d966): PASS
- D Temporary Jetpost unavailability (fail then recover, no loss/dup): PASS (simulated)
- E Traceability (log IDs/timestamps/latency, 7 events): PASS
- F Regression (production script hash unchanged, interval unchanged): PASS
- Runtime test with a real new Jetpost note: BLOCKED — requires OAuth connector
  authorization not granted in this mission. Not declared satisfied on simulations.

## Cost
EUR 0. No new provider, credential, infrastructure, or paid service.

## Rollback
Delete `workspace/jetpost-watcher-staging/`. Production watcher was never modified,
so no production rollback exists or is needed.

## Remaining blocker / next decision for Luca
Authorize a Jetpost MCP connector (OAuth sign-in held by connector, no API key) so the
existing 480s watcher worker can call `list_activity`/`search_notes`, dedupe by note ID
with the staging checkpoint logic, and wake the coordinator. Only then can a real-note
runtime test prove detection within 480s. Until then: PARTIAL, not RUNTIME_VERIFIED.
