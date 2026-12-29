# C02 — CORNER MONTE CARLO ENGINE V1
Date 2026-12-29 Europe/Rome. ISOLATED STAGING / PAPER €0 / SHADOW / NO BET. MC corrected by Luca: **100,000 simulations per match per model A and B** (not 20,000). Corners NOT in any product, no promotion, C03 NOT started.

## 1 Executive summary — PARTIAL
Independent corner MC engine built and run in staging on verified real data. A=Poisson baseline, B=Negative Binomial + Gaussian copula. Reproducible, market extraction, robustness, prospective registry implemented and tested. Historical PIT=0: predictive accuracy NOT demonstrated; walk-forward below is EVENT_TIME_PROXY descriptive only.

## 2 C01 verification — VERIFIED
Read REPORTS/C01-CORNER-DATA-AUDIT.md in full, re-queried external-sources database read-only: 7,270 rows both corners non-null, 0 duplicate fixture ids, 0 impossible values, total mean 9.648, date range 2023-08-11 to 2026-12-14. Matches C01.

## 3 Dataset used — VERIFIED
Descriptive/training/test: 7,270. PIT-verifiable: 0 (bulk import, no provider published timestamp). Coverage: I2 1,310; SP1 1,302; E0 1,290; I1 1,290; F1 1,044; D1 1,034. Seasons 2023/2024 2,132; 2024/2025 2,131; 2025/2026 2,132; 2026/2027 partial 875. 6/66 competitions. No half/interval/timeline, no team crosswalk to european-engine IDs.

## 4 Quality — VERIFIED
Duplicates 0, impossible 0, null excluded 1 per C01. League home means 5.10-5.61, away 4.12-4.69; home-away correlation -0.22 to -0.33 by league (independence assumption rejected).

## 5 Architecture — VERIFIED
Staging only: workspace/corner-intelligence-staging/corner_engine.py sha256 597f306a94688de4e84b32179dcdf7f1d942191a56ae5cfa719843e4225efaa6; tests sha256 66da74871b4c05e28ae1cf9d752d39012c5dc509eef224d268704a423f729f1a; prospective_registry.jsonl sha256 7023a0f5ef765b641f656f1e8f87f78305caee2595e89fcf77683e4f4a64d31c. Source DB opened mode=ro. No Champion/Baseline/ledger/production/product change.

## 6 Model A — VERIFIED BY TEST
Independent Poisson. lambda_h = home_for_shrunk * away_against_shrunk / league_mean_h; lambda_a symmetric. Empirical-Bayes shrink k=10 to league venue mean. Baseline solid, ignores overdispersion/correlation (declared limit).

## 7 Model B — VERIFIED BY TEST
Negative Binomial margins (r from league var: r=mu^2/(var-mu), 6.5-10.5) + Gaussian copula with league correlation -0.22..-0.33. Methodological improvement: overdispersion + negative dependence. Not artificial: parameters estimated from data.

## 8 Monte Carlo 100k — VERIFIED BY TEST
Example Espanol-Celta (SP1, past fixture, demo only): lambda 4.734/4.163 both models. A total mean 8.909 sd 2.973 p5/p95 4/14 over9.5 0.4008, 325 markets. B mean 8.906 sd 3.288 p5/p95 4/15 over9.5 0.3950, 366 markets. Seed 42, fingerprint A 6c2e0c641189 B 829ff39b4658, first-1000 reproducibility exact both. Benchmark: 100k A 0.20s, B 0.21s per match on this VM.

## 9 Market extraction — VERIFIED BY TEST
Total/home/away over lines x.5, multigol ranges, home handicap/difference, fair odds=1/p, full distribution retained in engine. Under extracted for statistical analysis only, operational=false always (Protocollo C). No half/interval/live markets generated: NOT AVAILABLE.

## 10 Robustness — PARTIAL
Shrink sensitivity example total lambda: k=0 8.760, 5 8.835, 10 8.897, 20 8.995, 50 9.169 (range 0.41). A/B over9.5 diff 0.006 example. Full parameter/window robustness grid NOT_RUN.

## 11 Validation — PARTIAL, PIT BLOCKED
Walk-forward EVENT_TIME_PROXY train 4,263 (<2025-08-01) test 3,007: A Brier over9.5 0.2511 logloss total 2.6409 MAE 2.728; B Brier 0.2496 logloss 2.6487 MAE 2.728. Mixed, no superiority demonstrated. STRICT_PIT=0 so historical predictive accuracy NOT claimed. Calibration curve NOT_RUN (insufficient PIT-clean sample).

## 12 Prospective PIT registry — VERIFIED BY TEST
Append-only hash-chained JSONL, verify (True,2) on shadow demo records explicitly labeled synthetic/past-fixture, NOT prospective evidence. Settlement appends separate record, originals never rewritten (tested). Real prospective accumulation NOT_RUN: needs future fixtures + team crosswalk.

## 13 Tests — VERIFIED BY TEST
17/17 PASS covering mission tests 1-15 plus MC100k default and Under-not-operational. Unit/integration on real DB read-only; runtime MC 100k real. Rollback = delete staging dir, source untouched.

## 14 Criteria
Data verified VERIFIED; simulations real 100k VERIFIED; A/B independent documented VERIFIED; reproducible VERIFIED; probabilities coherent VERIFIED BY TEST; markets correct VERIFIED BY TEST; registry works VERIFIED BY TEST; protected components unchanged VERIFIED; PIT prospective real BLOCKED (crosswalk/fixtures); calibration NOT_RUN; product inclusion BLOCKED by governance.

## 15 Costs/risks/limits
Cost €0, no new provider/dependency/credential. Risks: 6/66 coverage, no crosswalk, PIT=0, no pricing legality, correlation model Gaussian assumption.

## 16 Recommendation C03 (awaiting Luca, NOT started)
Team crosswalk verified sample, prospective shadow registry on future fixtures in 6 leagues, calibration after 500+ settled, pricing legality audit. Corners remain BLOCKED in products.

Verdict PARTIAL. PAPER €0 SHADOW NO BET.
