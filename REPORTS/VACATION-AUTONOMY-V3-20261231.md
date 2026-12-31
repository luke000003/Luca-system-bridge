# VACATION AUTONOMY V3 — external reviews implemented — 2026-12-31
Verdict PARTIAL (V3 package ready for EC2 deploy by parent/browser). PAPER EUR0.
Already VERIFIED before V3: EC2 deploy V2, OpenCode E2E PASS exit0, scheduling timer 2027-01-02..06 09:00 Europe/Rome active. Not re-declared BLOCKED.
Implemented from ChatGPT/Perplexity/Gemini/DuckDuckGo/Grok:
- Fencing token lease_generation monotonic; stale worker callback rejected; VERIFIED immutable.
- Evidence manifest provenance: mission/run/owner/reviewer/lease_generation/input+output commit/artifact path+sha256/exit/timestamps/review_status; read-back rehash; reviewer!=owner.
- STOP_ALL checks pre-claim/pre-worker/pre-callback/pre-publish.
- Error classification: timeout retry max2, 429 circuit-breaker pause, auth/billing BLOCKED, hash FAILED, reviewer unavailable BLOCKED, STOP_ALL no retry. No fallback around cost/security.
- Exact free model allowlist: OpenCode opencode/deepseek-v4.1-flash-free, Kilo kilo/kilo-auto/free, Gemini gemini-3.5-flash-lite (OFF fail-closed). OPENAI_API_KEY presence blocks Codex.
- Queue only P2/P3 read-only shadow; P0/P1 HOLD_FOR_HUMAN_REVIEW; owners OpenCode/Kilo only, Gemini OFF, Freebuff no automation.
- RAM/swap pre-dispatch (min 300MB available), VACATION_WINDOW_END 2027-01-07T00:00+01:00, circuit breaker persisted per provider.
- Policy gate blocks football probabilities/selections/odds/EV, spend, secrets.
Tests: unittest 27/27 PASS; vacation+adapters+V3 9/9 PASS; dry-run DONE verified lease_generation=1 manifest read-back.
Tarball multi-ai-vacation-autonomy-v3.tar.gz SHA256 9e3080a5528edc693c3869c56dd4e9bc915085d1704515ae9de75a5475bbd86a
Manifest MANIFEST-VACATION-V3.sha256 in package.
Next parent/browser: deploy V3 tarball EC2 verify SHA256, install tests, E2E innocuo, timer still active, queue hash. SSH freeze until Tailscale+recovery proven; Gemini stays OFF.
