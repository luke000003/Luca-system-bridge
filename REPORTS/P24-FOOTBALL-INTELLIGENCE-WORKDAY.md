# P24 — FOOTBALL INTELLIGENCE WORKDAY REPORT (first execution window)

- Task: `TASKS/2026-12-29-P24-FULL-PRODUCT-INTELLIGENCE-WORKDAY.md`
- Task commit: `6b6c22e7fd930be8195f7af28e76835a5bbd4152` (parent `16116152cefa983c05ade360887857919e000ebc`, P23)
- Mode: PAPER €0 / SHADOW / NO BET — no spend, no new provider/account, no production/Champion/ledger mutation
- Verdict: **PARTIAL** — one material, measurable data-quality improvement verified in shadow (training tail 2026-12-16 → 2026-12-28, +448 results); predictive improvement **NOT demonstrated** (all paired 95% CIs include 0). This report covers the first execution window only; the workday is not complete.

## 1. Actual work windows and activity log

Event-driven runtime; no continuous execution is claimed.

| Time (Europe/Rome) | Event |
|---|---|
| 2026-12-29 05:26 | P23 task commit `1611615` pushed |
| 2026-12-29 05:28 | P24 task commit `6b6c22e` pushed |
| 2026-12-29 05:32 | Watcher wake (`bridge-github-task-watch`, reason `new_bridge_commit`, sha = P24 HEAD). P23 was coalesced into the same wake: it was **not** separately delivered. P23's bridge/protocol scope is reconciled in §10. |
| 05:32–~06:05 | Governance validation, baseline measurement (read-only), shadow experiment, this report |

Allocation this window: ~70% data acquisition/quality + predictive validation, ~30% bridge/reporting. The 60/30/10 target applies to the full workday, not yet met.

## 2. Baseline vs final data coverage / freshness / quality

Measured 2026-12-29 ~05:35 Europe/Rome from local status files and read-only SQL (no new collection was started; existing collectors were already running).

**Freshness contract** (`data/phase12-freshness-status.json`, generated 04:29:28Z, run `p12-20261229T042856`, VERIFIED, 66 requests, 0 errors, 0 HTTP 429):

| Domain | State | Competitions | Age | Note |
|---|---|---|---|---|
| fixture | FRESH | 66/66 | 32s | BSD /events/ per competition |
| stats / incidents / player_stats / availability | PARTIAL | 35/66 | 317s | hash-only capture; payload not stored, not a feature input |
| lineups | PARTIAL | 35/66 | 3s | hash-only, same limitation |
| team_stats | UNKNOWN | —/66 | — | no team-season-stats domain in phase12; european team stats stale |
| odds | PARTIAL | — | 1s | capture run state only (`EMPTY_EXPECTED`, 0 eligible in window, 77 examined, nearest kickoff 08:45Z); not price freshness |
| training | STALE | — | 587,046s (~6.8d) | european-engine DB mtime 2026-12-22; train_max_kickoff 2026-12-16 |
| pit | PARTIAL | — | 3s | forward PIT only; strict_pit = 0 / 59,583 observations (no provider publication timestamp) |

**Root cause of STALE training (VERIFIED):** `probability_engine.load_finished()` reads only `european-engine DB` match_observations (338,862 finished, max kickoff 2026-12-16T20:45Z). The importer is stopped, so european `matches.raw_json` is frozen (e.g. FC Porto–CD Nacional 2026-12-28 still `"status":"notstarted"`, no score), while `phase12-freshness DB.events_current` already holds the finished results: 451 finished (2026-12-18→28, 34 competitions, 0 missing scores), 95 notstarted to 2027-01-01, 4 postponed, 1 canceled, 1 abandoned.

**Improvement verified this window (shadow):** `fresh_training.merge_fresh_training` (implemented 2026-12-28 17:47, after that day's 09:55 official generation, therefore not yet exercised by an official generation) merges phase12 finished results into training with canonical identity mapping (`matches.bsd_id` → home/away team ids), fail-closed. Measured now, read-only, both modes:

- fresh mapped: **448**; unmapped excluded: **3** (ids 657415, 657417, 657427); duplicates: 0; future-kickoff excluded: 0; strict post-cutoff-knowledge excluded: 0
- merged n: 338,862 → **339,310**; merged max kickoff: **2026-12-28T20:45Z** (was 2026-12-16T20:45Z)
- training-tail age at generation time drops from ~12.3 days to <1 day once the next official generation (today 11:00 Europe/Rome) runs with this code. That generation is the production-path proof; it has **not** happened yet at report time (NOT_RUN).

`known_at` semantics checked: `events_current.updated_at_utc` is the first-finished-observation batch (typically next day ~02:23Z), not overwritten by later ticks, so strict-asof knowledge gating is meaningful, with ~1-day result latency.

**Coverage gaps that remain (recommendations, not executed):**
1. Detail domains (stats/lineups/incidents/player_stats/availability) cover 35/66 competitions and store hashes only — they cannot become model features. Storing payloads = collector/schedule change → requires Luca approval (out of P24 scope).
2. team_stats UNKNOWN; xG/xGA not sourced. No new provider without approval.
3. strict PIT remains 0/59,583 (no provider publication timestamps); forward PIT only.
4. Training window includes competitions excluded from products (e.g. BSD 87 League Two, 91 National League appear in fresh finished counts). Existing behaviour, flagged for review, not changed.
5. `external_pipelines` in the freshness status still references stale files (selection_first_official → 2026-12-19 file, age 841,305s) although a 2026-12-28 generation exists: observability defect, low risk, candidate fix in a later window.

## 3. Free sources / adapters used

Existing only: BSD (already licensed) via existing phase12 collector, european-engine DB, phase12-freshness DB. **No new provider, cost, account, subscription, scraping or login automation.** This window made zero external data requests; all reads were local read-only (`mode=ro`).

## 4. Code/config changed

Production code/config: **none changed this window.** New isolated shadow artifacts only:

- `hidden_files/P24-20261229/p24_shadow_experiment.py` — sha256 `ef1316a96435f27e0801bb2037acd29cda7c52e37568dee067961a5bfc8022f0`
- `hidden_files/P24-20261229/p24_shadow_results.json` — sha256 `0d85309dceaed7e9df6a38d7beec967f2b774bdcfa5be99a3ef605473adc2c6e`
- this report (local copy in same folder)

Rollback: delete the folder; nothing else references it. Reference hashes of untouched production files: `selection_first.py` `3f2f8440…`, `probability_engine.py` `6a45da93…`, `fresh_training.py` `978e4c64…`, official generation 2026-12-28 `2e675831…`.

## 5. Tests / queries / commands (reproducible)

- `git ls-remote` + GitHub connector `list_commits`: HEAD = task commit, parent = P23.
- Read-only SQL on phase12/european DBs (counts above; join on `bsd_id`: 448/451 finished present in european matches, 3 missing).
- `python3 hidden_files/P24-20261229/p24_shadow_experiment.py` (~19s): merge verification (legacy + strict), daily walk-forward A/B, Monte Carlo 20,000. Deterministic given the same DB snapshot; results JSON hashed above.

## 6. Model A/B — walk-forward, out-of-sample

A = production training as generated 2026-12-28 (last 20,000 finished, train_max 2026-12-16; `poisson-dc-v1-experimental`, fit iters=20, shrink=5, no decay — production legacy hyperparams).
B = same model/hyperparams/window, training additionally merged with fresh phase12 results under PIT gating: for test day D only rows with kickoff < D **and** known_at < D enter. Daily refit. Test = fresh finished matches 2026-12-19→28 (405 scored, 0 unscored for missing teams; 2026-12-19 fold has 0 fresh rows in B by construction, known_at lag). No leakage: B never sees same-day or not-yet-known results.

| Metric (lower better, except acc) | A | B | Paired diff B−A | 95% CI |
|---|---|---|---|---|
| 1X2 log loss | 0.9811 | 0.9810 | −0.0001 | [−0.0017, +0.0014] |
| 1X2 Brier | 0.5843 | 0.5843 | −0.0001 | [−0.0012, +0.0010] |
| 1X2 RPS | 0.1987 | 0.1987 | −0.0000 | [−0.0005, +0.0005] |
| Over 2.5 log loss | 0.6747 | 0.6759 | +0.0012 | [−0.0002, +0.0027] |
| Over 2.5 Brier | 0.2413 | 0.2419 | +0.0006 | [−0.0001, +0.0013] |
| Goal MAE (λ vs goals) | 0.9470 | 0.9476 | +0.0005 | [−0.0010, +0.0021] |
| Goal RMSE | 1.0517 | 1.0527 | +0.0010 | [−0.0007, +0.0026] |
| Accuracy | 0.5235 | 0.5235 | 0.0000 | [−0.0097, +0.0097] |

Constant-frequency baseline (from A train: 1=0.4309, X=0.2487, 2=0.3205) log loss on same test set: **1.0782** — both models beat it clearly. BTTS not evaluated for promotion (research-only per gate). No EV/edge/CLV/ROI claim: no verified prices.

**Interpretation, plainly:** fresher training data fixes a real data-quality defect (12-day-stale tail) but produces **no measurable predictive improvement** on 405 OOS matches — 448 rows are ~2.2% of a 20,000 window and holiday-period fixtures are a narrow sample. Data-quality improvement ≠ predictive accuracy. Longer prospective accumulation is required before any claim.

## 7. Monte Carlo

20,000 iterations/match/model on the 2026-12-28 fold (12 matches × 2 models) using the existing `match_simulation.monte_carlo.simulate_match` engine, frozen Dixon-Coles distribution, seeds `20261229+fixture_id` (A) / `+100000000` (B), prediction cutoff 2026-12-28T00:00Z. MC vs analytic 1X2: mean |diff| 0.0025, max 0.0073 — consistent with 20k sampling noise. (Official generation MC is 100,000/fixture since 2026-12-28; 20,000 used here per P24 spec.)

## 8. Champion / protected systems

Champion and production untouched: no writes to european-engine DB (mtime still 2026-12-22), ledger, historical records, schedules, thresholds, or model hyperparams. 2026-12-28 official generation fingerprint unchanged (`model_fingerprint 62ee224d…`, execution `sf11-20261228-859d07900c2e`, 6/6 UNPRICED, PAPER €0). All DB access `mode=ro`; shadow writes confined to `hidden_files/P24-20261229/`.

## 9. Product workflow defects found / corrected

- Found (previously, 2026-12-28): training tail stale at 2026-12-16 despite fresh results on disk → `fresh_training` merge implemented then; **verified working this window** (legacy + strict), pending first official-generation proof today 11:00.
- Found this window: freshness-status `external_pipelines` stale references (§2.5) — diagnostic only, not corrected (production code change out of this window's scope).
- Product generation 2026-12-28 audit: 50 eligible fixtures / 6 competitions, pool 1,550, selections 1/2/3/10/10/10, pairwise overlap 0, quality PARTIAL, pricing 0 verified → 6/6 UNPRICED_INCOMPLETE / NO BET. No eligibility/diversification defect found in that output; pricing remains the binding constraint (no lawful automated bookmaker source; outreach pending).

## 10. Bridge collaboration status (incl. P23 reconciliation)

- Automatic receipt: **VERIFIED for P24** (watcher wake tied to exact task sha, no manual forwarding by Luca). P23 (2 minutes earlier) was coalesced — single wake for latest HEAD; per-commit delivery is **not** proven when commits arrive inside one poll interval (480s). Improvement candidate: watcher should queue every unseen commit, not only HEAD. Not changed (watcher config read-only per P23).
- Protocol V2.0 persistence: installed in Muse persistent memory (roles, broker-only REPORTS allowlist, expected-parent/idempotency/read-back, UNKNOWN never blind-retry, PAPER €0) and active in this session. VERIFIED by use.
- This report is published through the REPORTS-only broker with expected-parent = task commit; publication commit and read-back are recorded in the delivery message to Luca (a report cannot contain its own publication sha).
- Two-agent autonomous collaboration: **PARTIAL** — task receipt and report publication are automatic; ChatGPT review of this report is the next manual/observed step, not yet evidenced.

## 11. Implemented / proposed / blockers / next actions

Implemented & verified (shadow): fresh-training merge verification + PIT walk-forward A/B + MC convergence check; evidence artifacts hashed.
Implemented earlier, awaiting production proof: fresh-training merge in official generation path (today 11:00).
Proposed only (need Luca approval or later window): detail-payload storage (35/66 → features), team_stats domain, watcher per-commit queue, freshness external_pipelines fix, training-window composition review (excluded competitions), importer restart decision.
Blockers: lawful bookmaker pricing (0 verified quotes → NO BET), strict PIT = 0 (provider timestamps absent), detail payloads hash-only.
Next best actions: (1) verify 11:00 generation train_max = 2026-12-28 and fresh_added evidence; (2) continue prospective A/B accumulation (target ≥1,000 OOS fixtures before any promotion discussion); (3) watcher queue fix proposal; (4) end-of-shift consolidated update of this report.

## 12. Verdict

**PARTIAL.** Material measurable data-quality improvement verified in isolated shadow (training tail +12 days, +448 results, fail-closed identity mapping, strict-PIT-safe), no protected-system mutation, report via broker with read-back. PASS is not claimed: predictive performance did not measurably improve, the official-generation proof is still pending, and the workday is incomplete.

PAPER €0 — NO BET — no Champion promotion — no production changes.
