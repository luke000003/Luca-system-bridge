# P24 — FOOTBALL INTELLIGENCE WORKDAY REPORT (updated under P25)

- Task: `TASKS/2026-12-29-P24-FULL-PRODUCT-INTELLIGENCE-WORKDAY.md`
- Task commit: `6b6c22e7fd930be8195f7af28e76835a5bbd4152` (parent `16116152cefa983c05ade360887857919e000ebc`, P23)
- Continuation task: `TASKS/2026-12-29-P25-P24-CONTINUATION-AND-11AM-PROOF.md`, commit `f644e0f8`
- Mode: PAPER €0 / SHADOW / NO BET — no spend, no new provider/account, no production/Champion/ledger mutation, no generation rerun
- Verdict: **PARTIAL** — the shadow fresh-training merge is now **proven consumed by the scheduled official generation of 2026-12-29** (train_max_kickoff 2026-12-28, fresh_added 448, fail-closed unmapped 3); predictive improvement remains **NOT demonstrated** (A/B n=405, every paired 95% CI includes 0, result **inconclusive**); pricing remains 0 verified quotes → 6/6 UNPRICED / NO BET; strict provider-publication PIT remains **0**.

## 1. Actual work windows and activity log (corrected under P25)

Event-driven runtime; no continuous execution is claimed. **Correction:** the first version of this report described activity "05:32–~06:05 Europe/Rome"; that is unsupported. The report publication commit timestamp is 04:37:25Z = **05:37:25 Europe/Rome**, and the local shadow artifacts carry matching mtimes (experiment script 04:35Z, results/report 04:37Z). The corrected first window is **05:32–05:37 Europe/Rome**; no activity after 05:37 is claimed for that window.

| Time (Europe/Rome) | Event |
|---|---|
| 2026-12-29 05:26 | P23 task commit `1611615` pushed |
| 2026-12-29 05:28 | P24 task commit `6b6c22e` pushed |
| 2026-12-29 05:32 | Watcher wake (`bridge-github-task-watch`, reason `new_bridge_commit`, sha = P24 HEAD). P23 was coalesced into the same wake: it was **not** separately delivered. P23's bridge/protocol scope is reconciled in §10. |
| 05:32–05:37 | Governance validation, baseline measurement (read-only), shadow experiment, this report (first version) |
| 2026-12-29 10:55:30 | Scheduled official generation executed (see §2A; execution timestamp 09:55:30Z, label `SCHEDULED_OFFICIAL`, not triggered or rerun by this task) |
| P25 window | Read-only inspection of the already-scheduled generation output and executions log; corrections in §1/§2/§6; this updated report. No generation, collector or schedule was triggered, rerun, rescheduled or modified. |

Allocation in the first window was predominantly data acquisition/quality + predictive validation, with the remainder bridge/reporting. The 60/30/10 target applies to the full workday and is not claimed as met.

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
| training | STALE (at 05:35, before the scheduled generation) | — | 587,046s (~6.8d) | european-engine DB mtime 2026-12-22; train_max_kickoff 2026-12-16 in the then-latest official generation |
| pit | PARTIAL | — | 3s | forward PIT only; **STRICT_PIT = 0 / 59,583** observations (no provider publication timestamp) |

**PIT terminology (corrected/clarified under P25).** Three distinct times must not be conflated: (a) **source-observation time** — when the provider's data was observed by our collector; (b) **provider publication time** — when the provider first published the datum, which is **not supplied** by the current source, hence STRICT_PIT = 0/59,583; (c) **local ingestion time** — when the datum was written locally (e.g. `events_current.updated_at_utc`, the first-finished-observation batch). Forward PIT and kickoff-gated legacy loading are **not** strict provider-time PIT, and provider-time PIT is **not complete**. The 2026-12-29 generation itself records this honestly: `temporal_mode = LEGACY_LOAD_KICKOFF_GATED`, `temporal_strict = false`, `fresh_strict_asof = false`, data-quality reasons include `LEGACY_LOAD_NOT_STRICT_ASOF`, and every Monte Carlo manifest carries `pit.status = PROXY_PIT`, `strict_pit = false`, `provider_publication_present = false`.

**Root cause of STALE training (VERIFIED):** `probability_engine.load_finished()` reads only european-engine DB match_observations (338,862 finished, max kickoff 2026-12-16T20:45Z). The importer is stopped, so european `matches.raw_json` is frozen (e.g. FC Porto–CD Nacional 2026-12-28 still `"status":"notstarted"`, no score), while phase12-freshness `events_current` already holds the finished results: 451 finished (2026-12-18→28, 34 competitions, 0 missing scores), 95 notstarted to 2027-01-01, 4 postponed, 1 canceled, 1 abandoned.

**Shadow merge verification (first window, read-only):** `fresh_training.merge_fresh_training` (implemented 2026-12-28 17:47, after that day's official generation) merges phase12 finished results into training with canonical identity mapping (`matches.bsd_id` → home/away team ids), fail-closed. Measured in shadow, both modes:

- fresh mapped: **448** of 451 finished candidates; unmapped excluded fail-closed: **3** (ids **657415, 657417, 657427**); duplicates: 0; future-kickoff excluded: 0; strict post-cutoff-knowledge excluded: 0
- merged n: 338,862 → **339,310**; merged max kickoff: **2026-12-28T20:45Z** (was 2026-12-16T20:45Z)

Shadow verification alone did **not** prove the official generation consumed the merge; that proof is §2A below.

`known_at` semantics checked: `events_current.updated_at_utc` is the first-finished-observation batch (typically next day ~02:23Z), not overwritten by later ticks, so strict-asof knowledge gating is meaningful, with ~1-day result latency. This is local ingestion/observation time, not provider publication time (see PIT note above).

**Coverage gaps that remain (recommendations, not executed):**
1. Detail domains (stats/lineups/incidents/player_stats/availability) cover 35/66 competitions and store hashes only — they cannot become model features. Storing payloads = collector/schedule change → requires Luca approval (out of P24/P25 scope).
2. team_stats UNKNOWN; xG/xGA not sourced. No new provider without approval.
3. STRICT_PIT remains 0/59,583 (no provider publication timestamps); forward/proxy PIT only.
4. Training window includes competitions excluded from products (e.g. BSD 87 League Two, 91 National League appear in fresh finished counts). Existing behaviour, flagged for review, not changed.
5. `external_pipelines` in the freshness status still references stale files (selection_first_official → 2026-12-19 file, age 841,305s) although a 2026-12-28 generation exists: observability defect, low risk, candidate fix in a later window.

## 2A. P25 proof — scheduled official generation 2026-12-29 consumed the fresh-training merge

Read-only inspection only; the generation was **not** triggered, rerun, rescheduled or modified by P25. Source artifacts (local, reproducible):

- `workspace/scommesse-luca/data/selection-first-official-20261229.json` — 895,184 bytes, sha256 `30c4e4b5912a47767177c6c623944f93012c037882dcd635a394920b2f34b6b2`
- `workspace/scommesse-luca/data/selection-first-official-executions.jsonl` — contains the matching execution record (same execution_id, timestamps, quality metrics)

Verified facts from those artifacts:

| Field | Value |
|---|---|
| execution_id | `sf11-20261229-68a531dbc4b7` |
| execution_label / origin | `SCHEDULED_OFFICIAL` / `SCHEDULED_OFFICIAL`; `manual_rerun = null` |
| created_at_utc | `2026-12-29T09:55:30.361083+00:00` (10:55:30 Europe/Rome, the scheduled ~11:00 generation) |
| mode / stake / budget | `PAPER_SHADOW` / 0 / €0 |
| snapshot_id | `sf11-snap-53f660a773a8f38c` |
| snapshot_hash (SHA256) | `53f660a773a8f38cd0f4bc29b3d0db4025e8e749b5d860f8cb47826e37e11433` |
| candidate_pool_hash | `566ab5c86017ff770096eef59fffc040e0b988a408452c1abae8c75cda82b130` |
| eligible fixtures / competitions with fixtures | **48 fixtures / 7 competitions** (66 competitions total, 63 fixtures in window, 15 excluded-competition fixtures, 0 excluded women, 0 excluded unknown-identity) |
| candidate pool | **1,488** (1,440 unique candidates; 36 unique fixtures used) |
| model | `poisson-dc-v1-experimental`, model_fingerprint `c45c53d475b6c1c3918cb0937277be27a2e7928407b941f9c0192d3fca0ada3b` |
| train_n / train_fingerprint | 20,000 / `fe569a7cb49af3156f1070bc88963b07d18d37e9735f12945d2464199b666d13` |
| train_max_kickoff_utc | **`2026-12-28T20:45:00+00:00`** (21:45 Europe/Rome) — reaches 2026-12-28, vs 2026-12-16 in the 2026-12-28 generation (`sf11-20261228-859d07900c2e`, model_fingerprint `62ee224d…`) |
| fresh_training (in-generation evidence) | source `phase12-freshness database events_current finished`; **fresh_mapped 448, fresh_added 448** (kickoff range 2026-12-18T15:00Z → 2026-12-28T20:45Z), **fresh_unmapped_excluded 3, ids [657415, 657417, 657427]**, fresh_duplicate_excluded 0, fresh_future_kickoff_excluded 0, fresh_post_cutoff_knowledge_excluded 0, merged_n 339,310, merged_max_kickoff 2026-12-28T20:45Z |
| reconciliation vs shadow | exact: 451 finished candidates = 448 mapped + 3 excluded, identical unmapped ids, zero duplicates/future/PIT-gate exclusions. Unmapped identities remained fail-closed (excluded, not guessed). |
| temporal / PIT state | `temporal_mode = LEGACY_LOAD_KICKOFF_GATED`, `temporal_strict = false`, `fresh_strict_asof = false`, `train_excluded_kickoff_ge_now = 0`, `fixtures_excluded_kickoff_le_now = 0`; MC manifests `PROXY_PIT`, `strict_pit = false`, `provider_publication_present = false` → **STRICT_PIT still 0**; no future-fixture or kickoff-gate violation, but strict provider-publication PIT is not claimed |
| Monte Carlo | 100,000 iterations/fixture × 48 fixtures = 4,800,000 total, 0 failed, 48/48 manifests validated/complete, analytic control on, tolerance 0.02, tolerance breaches 0, **max \|MC − analytic\| = 0.005159** |
| products / cardinality | SINGOLA 1, DOPPIA 2, TRIPLA 3, MULTIGOL 10, MIX 10, IBRIDA 10 (**1/2/3/10/10/10**, all `cardinality_status = EXACT`, 36 selections total) |
| diversity | pairwise overlap **0** shared selections and 0 shared fixtures across all 15 product pairs; no identical selection sets |
| pricing | bookmakers checked separately: stanleybet, bet365, eurobet; `quotes_available = 0` → **0/108** verified prices (36 selections × 3 bookmakers); all 6 products `price_status = UNPRICED_INCOMPLETE`, reason `NO_COMPLETE_SINGLE_BOOKMAKER_VERIFIED_PRICE`, `executable = false`, `price_verified = false` → **6/6 UNPRICED / NO BET** |
| identity / joint | `identity_status = PARTIAL`, `joint_status = JOINT_PROBABILITY_UNVALIDATED` |
| freshness governance | gate_result `PARTIAL`, simulation_allowed true under policy `fresh-data-governance-20261228-v1`; freshness snapshot `freshsnap-aec5b14c0922e402acf3b037` |
| protected state | `legacy_ledger_touched = false`, `legacy_migration = NONE`, stake 0, PAPER €0. The model_fingerprint differs from 2026-12-28 because the training window changed (fresh merge); this is a refit fingerprint, **not** a Champion promotion — no promotion is claimed or authorized. |

Note on artifacts: a separate file `selection-first-official-20261229-MANUAL_RERUN_EXCLUDED_COMPETITIONS_20261229.json` (execution `sf11-20261229-29012cfdb389`, 18:36:34Z) exists in the same data directory. It is **not** the scheduled official generation and was not used for this proof; the proof above rests solely on the `SCHEDULED_OFFICIAL` execution `sf11-20261229-68a531dbc4b7`.

**Conclusion of the P25 first action:** the shadow fresh-training improvement safely reached the scheduled official generation: train_max_kickoff advanced 2026-12-16 → 2026-12-28, fresh_added reconciles exactly (448 mapped / 3 fail-closed unmapped), duplicates/future fixtures/kickoff-gate violations are zero, product counts are internally consistent, and protected production/Champion/ledger state was not mutated. What this does **not** prove: predictive improvement (§6, inconclusive), strict PIT (still 0), or any priced/executable product (0/108, NO BET).

## 3. Free sources / adapters used

Existing only: BSD (already licensed) via existing phase12 collector, european-engine DB, phase12-freshness DB. **No new provider, cost, account, subscription, scraping or login automation.** The P24 first window and the P25 inspection made zero external data requests; all reads were local read-only.

## 4. Code/config changed

Production code/config: **none changed in the P24 first window or by P25.** Isolated shadow artifacts only (first window):

- `hidden_files/P24-20261229/p24_shadow_experiment.py` — sha256 `ef1316a96435f27e0801bb2037acd29cda7c52e37568dee067961a5bfc8022f0`
- `hidden_files/P24-20261229/p24_shadow_results.json` — sha256 `0d85309dceaed7e9df6a38d7beec967f2b774bdcfa5be99a3ef605473adc2c6e`
- this report (local copy in same folder; updated version prepared under P25)

Rollback: delete the folder; nothing else references it. Reference hashes of untouched production files: `selection_first.py` `3f2f8440…`, `probability_engine.py` `6a45da93…`, `fresh_training.py` `978e4c64…`, official generation 2026-12-28 `2e675831…`. The 2026-12-29 generation's own MC code-version block independently records `selection_first.py` `3f2f8440e2229c2f3d1494382f682e59d42e2da980015286700af837c9d4f7ae`, consistent with no production code change between the shadow verification and the scheduled generation.

## 5. Tests / queries / commands (reproducible)

- `git ls-remote` + GitHub connector `list_commits`: HEAD = task commit, parent = P23 (first window).
- Read-only SQL on phase12/european DBs (counts in §2; join on `bsd_id`: 448/451 finished present in european matches, 3 missing).
- `python3 hidden_files/P24-20261229/p24_shadow_experiment.py` (~19s): merge verification (legacy + strict), daily walk-forward A/B, Monte Carlo 20,000. Deterministic given the same DB snapshot; results JSON hashed above.
- P25 read-only verification: parsed `data/selection-first-official-20261229.json` (sha256 in §2A) and grepped `data/selection-first-official-executions.jsonl` for `sf11-20261229-68a531dbc4b7`; extracted `snapshot.discovery_stats` (incl. `fresh_training`, `monte_carlo`, `mc_manifests`), `quality_metrics`, and `stage_b.products`. No writes, no rerun.

## 6. Model A/B — walk-forward, out-of-sample (inconclusive)

A = production training as generated 2026-12-28 (last 20,000 finished, train_max 2026-12-16; `poisson-dc-v1-experimental`, fit iters=20, shrink=5, no decay — production legacy hyperparams).
B = same model/hyperparams/window, training additionally merged with fresh phase12 results under PIT gating: for test day D only rows with kickoff < D **and** known_at < D enter. Daily refit. Test = fresh finished matches 2026-12-19→28 (**n=405** scored, 0 unscored for missing teams; 2026-12-19 fold has 0 fresh rows in B by construction, known_at lag). No leakage: B never sees same-day or not-yet-known results. Definitions, hyperparameters, cutoffs, seeds and this result set are preserved unchanged under P25; no tuning on the test set.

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

**Interpretation, plainly (explicit under P25): the first-window A/B result is inconclusive.** Every paired 95% CI includes zero, and **B is not demonstrated to outperform A** on any metric; point estimates are mixed in sign (1X2 trivially favouring B, Over 2.5/goals trivially favouring A). Fresher training data fixes a real data-quality defect (12-day-stale tail) but produces **no measurable predictive improvement** on 405 OOS matches — 448 rows are ~2.2% of a 20,000 window and holiday-period fixtures are a narrow sample. Data-quality improvement ≠ predictive accuracy.

**Cumulative prospective update under P25: NOT_RUN beyond n=405.** No new settled OOS evaluation was performed in this update; the preserved result set above stands as the cumulative evidence. Target remains at least **1,000 unique OOS fixtures** before discussing promotion — a minimum evidence target, not a guarantee of statistical power or permission to promote. No BTTS promotion, EV/edge/ROI/CLV claims, betting selections or prices without separate valid evidence.

## 7. Monte Carlo

Shadow check (first window): 20,000 iterations/match/model on the 2026-12-28 fold (12 matches × 2 models) using the existing `match_simulation.monte_carlo.simulate_match` engine, frozen Dixon-Coles distribution, seeds `20261229+fixture_id` (A) / `+100000000` (B), prediction cutoff 2026-12-28T00:00Z. MC vs analytic 1X2: mean |diff| 0.0025, max 0.0073 — consistent with 20k sampling noise.

Official generation 2026-12-29 (§2A): **100,000 iterations/fixture**, 48 fixtures, 4,800,000 total iterations, 0 failures, max |MC − analytic| **0.005159**, 0 tolerance breaches (tolerance 0.02), 48/48 manifests complete/validated. MC probabilities are model-internal (PAPER_SHADOW_ONLY, `mc_eligible_strict = false`); they are not market prices and support no EV claim.

## 8. Champion / protected systems

Champion and production untouched by P24/P25: no writes to european-engine DB (mtime still 2026-12-22), ledger, historical records, schedules, thresholds, or model hyperparams. 2026-12-28 official generation fingerprint unchanged (`model_fingerprint 62ee224d…`, execution `sf11-20261228-859d07900c2e`, 6/6 UNPRICED, PAPER €0). The 2026-12-29 scheduled generation records `legacy_ledger_touched = false`, stake 0; its different model_fingerprint (`c45c53d4…`) reflects the fresher training window, not a Champion change or promotion. All P24/P25 DB/file access read-only; shadow writes confined to `hidden_files/P24-20261229/`.

## 9. Product workflow defects found / corrected

- Found (2026-12-28): training tail stale at 2026-12-16 despite fresh results on disk → `fresh_training` merge implemented then; verified in shadow in the P24 first window; **proven in the scheduled official generation 2026-12-29 under P25** (§2A).
- Found in first window: freshness-status `external_pipelines` stale references (§2.5) — diagnostic only, not corrected (production code change out of scope).
- Product generation 2026-12-28 audit: 50 eligible fixtures / 6 competitions, pool 1,550, selections 1/2/3/10/10/10, pairwise overlap 0, quality PARTIAL, pricing 0 verified → 6/6 UNPRICED_INCOMPLETE / NO BET.
- Product generation 2026-12-29 (§2A): 48 eligible fixtures / 7 competitions, pool 1,488, selections 1/2/3/10/10/10, pairwise overlap 0, identity PARTIAL, joint UNVALIDATED, pricing 0/108 → 6/6 UNPRICED_INCOMPLETE / NO BET. No eligibility/diversification defect found in either output; pricing remains the binding constraint (no lawful automated bookmaker source; outreach pending).

## 10. Bridge collaboration status (incl. P23 reconciliation)

- Automatic receipt: **VERIFIED for P24** (watcher wake tied to exact task sha, no manual forwarding by Luca). P23 (2 minutes earlier) was coalesced — single wake for latest HEAD; per-commit delivery is **not** proven when commits arrive inside one poll interval (480s). Improvement candidate: watcher should queue every unseen commit, not only HEAD. Not changed (watcher config read-only per P23/P25).
- Protocol V2.0 persistence: installed in Muse persistent memory (roles, broker-only REPORTS allowlist, expected-parent/idempotency/read-back, UNKNOWN never blind-retry, PAPER €0) and active in this session. VERIFIED by use.
- This report is published through the REPORTS-only broker with expected-parent/idempotency/read-back; publication commit and read-back are recorded in the delivery message to Luca (a report cannot contain its own publication sha). If broker publication fails or status is UNKNOWN: stop and reconcile read-only, never blind-retry, no direct GitHub report-write fallback.
- Two-agent autonomous collaboration: **PARTIAL** — task receipt and report publication are automatic; ChatGPT review of this report is the next observed step.

## 11. Implemented / proposed / blockers / next actions

Implemented & verified: fresh-training merge verification (shadow) + PIT walk-forward A/B + MC convergence check; **scheduled-generation consumption proof (§2A)**; report chronology/PIT/A-B corrections (§1/§2/§6). Evidence artifacts hashed.
Proposed only (need Luca approval or a later window): detail-payload storage (35/66 → features), team_stats domain, watcher per-commit queue, freshness external_pipelines fix, training-window composition review (excluded competitions), importer restart decision.
Blockers: lawful bookmaker pricing (0/108 verified quotes → NO BET), STRICT_PIT = 0 (provider publication timestamps absent; proxy/forward PIT only), detail payloads hash-only, identity PARTIAL, joint probability UNVALIDATED.
Next best action (single): continue prospective A/B accumulation through already-authorized processes until ≥1,000 unique OOS fixtures, then re-evaluate paired metrics with uncertainty before any promotion discussion. Pricing authorization outreach remains pending in parallel; no scraping before written consent.

## 12. Verdict

**PARTIAL.** Material measurable data-quality improvement verified end-to-end: shadow merge (448 mapped / 3 fail-closed unmapped) **and** its consumption by the scheduled official generation 2026-12-29 (execution `sf11-20261229-68a531dbc4b7`, train_max_kickoff 2026-12-28T20:45Z, MC 100k max err 0.005159, cardinality 1/2/3/10/10/10, overlap 0), with no protected-system mutation and no generation rerun. PASS is not claimed: predictive performance did not measurably improve (A/B n=405, all paired 95% CIs include 0, inconclusive), STRICT_PIT remains 0, pricing is 0/108 with 6/6 UNPRICED / NO BET, and prospective validation is below the 1,000-fixture evidence target.

PAPER €0 — NO BET — no Champion promotion — no production changes.
