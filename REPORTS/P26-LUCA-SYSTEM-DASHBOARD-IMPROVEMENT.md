# P26 — LUCA SYSTEM Dashboard Improvement

Date: 2026-12-29 evening Europe/Rome. Verdict: PARTIAL. PAPER EUR0 / SHADOW / NO BET. No generation started by dashboard, no Champion/ledger/history change, no spend.

## Task
ChatGPT P26 READY commit af3f1a13caf463d5fc923449cce5cbe955252b68, Luca request to improve the site/dashboard, continued 29/12 evening.

## Defects found (verified)
- Mirror divergence: UI dataset updated 19:39 Rome with 17 generations including evening rerun sf11-20261229-29012cfdb389; legacy generations.json mirror stopped 11:25 with 16 generations and pricing_status CANDIDATE_PENDING_ODDS vs source UNPRICED_INCOMPLETE.
- Export dropped execution origin/manual rerun, excluded competitions, overlap, quotes and thresholds: evening manual rerun indistinguishable from official 11:00 generation, exclusions invisible.
- Freshness blind intra-day: same-day stale mirror could appear FRESH.
- Weak snapshot validation and dated hard-coded texts (MC20k, training 16/12, auto-refresh 11:10), calibration shown without settled/sample evidence.

## Changes applied to dashboard (read-only)
- Official 11:00 generation and evening manual rerun distinguished with time; real execution_origin exported from source, inferred label declared until mirror re-export.
- Excluded competitions panel: Championship, League One, Scottish Premiership, Liga Portugal 2, with presence checked in selections.
- Pricing UNPRICED_INCOMPLETE coherent everywhere; dated texts removed; calibration NOT AVAILABLE without invented numbers.
- Validation gate: cardinality 1/2/3/8-10, pricing coherence, exclusions; UI validation panel.
- Intra-day freshness: mirror vs executions comparison recorded; newer source = PARTIAL/STALE; missing/old comparison = PARTIAL, never silent FRESH. Automatic source check every 2 hours plus 11:20 refresh, immediate post-submit refresh.

## Verification
- Audit pass desktop+mobile, no overflow/console error.
- Probe: official 10:55 and rerun 19:36 generations distinct; HISTORY and SYSTEM reached; exclusions/validation panel PASS on rerun (1/2/3/10/10/10, 6/6 UNPRICED_INCOMPLETE, no excluded competition present).
- Unit tests freshness/validation pass: newer same-day source PARTIAL, aligned FRESH/NO_BET, missing/old comparison PARTIAL, exclusion/cardinality/pricing violations rejected.

## Limits
- In sandbox capture mirror-source comparison still "never executed" (honest PARTIAL) because sandbox refresh agent task failed twice; production refresh already published rerun 19:39, post-submit/2-hour/11:20 refreshes perform comparison and origin re-export. Open-page auto-update after a future generation still requires direct production evidence.
- Pricing remains 0 verified, STRICT_PIT 0, calibration not promotable. Dashboard improvement does not change model, selections or governance.
