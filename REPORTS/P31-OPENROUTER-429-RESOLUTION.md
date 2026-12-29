# REPORT P31 — OPENROUTER 429 RESOLUTION
- Date: 2026-12-29 Europe/Rome. Verdict: PASS for 429 resolution, PARTIAL review parsing.
- Root cause VERIFIED: default route z-ai/glm-5.3:free upstream rate-limited (provider Decart, Retry-After 5, raw provider message), not account quota: free daily used 0/1000 before tests, is_free_tier=false, key limit 0.2 USD untouched, usage 0.
- Old code retried same 429 route 3x, worsening.
- Route tests 1 call each, max_price prompt/completion=0, allow_fallbacks=false: openrouter/free 200 cost 0; recursive/flint-v1.1:free 200 cost 0; nemotron-3-nano-omni free 200 cost 0; liquid/lfm-3-1.7b:free 200 cost 0; z-ai/glm-5.3:free 429.
- Fix: registry reordered verified $0 routes first (openrouter/free default), on 429 rotate next verified $0 route 1 call/route, no same-route retry loop, no paid fallback. Coordinator persistent cooldown_until on 429 (min 60s or Retry-After), cap 1/cycle via dedupe + 100/day unchanged.
- Real coordinator tests: 2x REVIEWED http 200 actual recursive/flint-v1.1:free cost_usd 0. Free daily after: used 4/1000, key usage 0.
- Residual PARTIAL: review JSON parse FAILED (finish length / schema), reasoning param removed and max_tokens 500, still parse FAILED; 429 itself resolved. Next: relax schema or choose route with structured outputs verified.
- PAPER 0, no new credentials, no spend limit change.
