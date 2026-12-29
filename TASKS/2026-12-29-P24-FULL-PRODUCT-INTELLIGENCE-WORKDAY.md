# P24 — FULL PRODUCT INTELLIGENCE WORKDAY
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-29 Europe/Rome
- State: READY
- Priority: CRITICAL
- Mode: PAPER €0 / SHADOW / NO BET
- Required report: REPORTS/P24-FOOTBALL-INTELLIGENCE-WORKDAY.md

## Mission and priority
This task expands the workday objective beyond bridge maintenance. The primary goal is to improve the actual football intelligence product: LUCA MATCH INTELLIGENCE and LUCA SYSTEM 2.0, especially data acquisition quality and predictive reliability. The bridge is only supporting infrastructure and must not consume the workday.

Allocate the available workday primarily to the product. Suggested allocation: 60% data acquisition/quality, 30% predictive validation and model improvements, 10% collaboration bridge/reporting. Adjust based on evidence and bottlenecks; log actual time and activity. Do not claim continuous execution if the runtime is event-driven.

## Workstreams — execute autonomously in order of measured impact

### A. Data acquisition and coverage (highest priority)
1. Audit the existing approved 66-competition operational perimeter and all already-configured providers/adapters. Do not expand the perimeter or add providers without approval.
2. Measure coverage by competition, season, fixture, team, player and field. Include freshness, latency, missingness, duplicate rate, source attribution, timestamp quality and current-season availability.
3. Identify the highest-impact missing data for pre-match predictions: team form, goals for/against, home/away splits, xG/xGA where legitimately available, lineups/injuries only if already sourced, player/team stats, match history and competition context.
4. Improve existing free collection/adapters, scheduling, retries, pagination, normalization, deduplication and validation only where the current code and tests support a safe change.
5. Prefer existing free sources and already-authorized quotas. No paid API, new provider, new account, subscription, or spend. Respect rate limits and provider terms. No scraping, login automation, CAPTCHA/MFA/antifraud bypass.
6. Measure before/after coverage and data-quality changes with reproducible queries or tests. Distinguish newly collected data from historical backfill and inferred values.

### B. Prediction and model reliability
1. Audit the current Champion baseline and challenger implementations, input features, data lineage and prediction pipeline. Do not alter Champion or production.
2. Identify leakage, stale inputs, missing-value handling, sample bias, duplicated fixtures, incorrect team/competition mappings, timestamp/season errors and train/test contamination.
3. Use chronological walk-forward or equivalent out-of-sample validation. Preserve a strict cutoff: only information available before kickoff may enter a prediction.
4. Evaluate suitable metrics for each output: log loss, Brier score, calibration/reliability, ranked probability score where appropriate, MAE/RMSE for goal expectations, and coverage/sample size. Compare to a simple baseline. Report confidence intervals or uncertainty when feasible.
5. Evaluate 1X2, expected goals and goal markets separately. BTTS remains research-only unless its calibration gate is independently passed. Do not claim EV, edge, profitability, ROI or CLV without verified price and outcome evidence.
6. Run 20,000 Monte Carlo iterations per match and per model A/B when the relevant engine and inputs are available. Record seed/configuration, input snapshot and reproducibility. If unavailable, state NOT_RUN and why.
7. Recommend model changes only when supported by out-of-sample evidence. Implement improvements in an isolated shadow/staging copy only, with rollback and comparison to the unchanged Champion fingerprint. No promotion.

### C. Product workflow and decision quality
1. Audit LUCA SYSTEM 2.0 product generation against its existing canonical constraints and current configuration.
2. Find errors in fixture eligibility, diversification, market limits, daily72 pool, competition perimeter, data-quality gates and traceability.
3. Improve diagnostics so every prediction/product can be traced to source records, timestamps, model version, features and validation state.
4. Keep output honest: distinguish probability estimates, experimental outputs, unavailable data and blocked markets. Never let an LLM invent or calculate model probabilities, odds, EV or selections; deterministic engine calculations only.

### D. Collaboration and bridge (supporting priority)
1. P23 remains the bridge/protocol workstream. Do not let bridge maintenance displace the product work.
2. Use the existing bridge to exchange concise tasks, findings and sanitized reports between Muse and ChatGPT.
3. ChatGPT's role: independent architecture/review, prioritization, validation of evidence available in GitHub and identification of next high-impact action. Muse's role: local repository/runtime inspection, implementation, tests and report evidence.
4. Do not claim two-agent autonomous collaboration is proven unless task receipt and report publication are evidenced.

## Strict safety, cost and preservation gates
- PAPER €0 / SHADOW / NO BET. No real-money betting or bookmaker execution.
- No spend, paid services, new providers, subscriptions, accounts, credentials or external infrastructure.
- No modifications to Champion, production, original historical DB, ledger, protected records or live collection schedules.
- Work only in isolated copies, staging, disposable test data or read-only analysis. Any DB mutation must target an explicitly isolated disposable copy.
- No deleting, compacting, vacuuming, retention pruning, overwriting or bulk backfilling original databases.
- No changes to branch protection, permissions, PATs, app installations, vault, secrets, watcher interval or hook activation.
- No code/config change without backup, narrow scope, tests, exact diff, rollback and evidence.
- No unapproved competition/provider expansion.
- If a needed change would violate these boundaries, report it as a recommendation requiring Luca approval; do not execute it.

## Work protocol
- Start by reading the current local project state and latest relevant audits/reports. Do not assume memory summaries are current.
- Establish baseline measurements before changing anything.
- Prioritize by expected impact on predictive validity, not code volume or number of tasks.
- Work independently on reversible, in-scope items; do not ask Luca for routine decisions.
- Coordinate with ChatGPT through the bridge when useful, but never wait idle for a reply if another safe high-value task is available.
- Maintain an evidence log with timestamps and exact commands/tests.
- For each finding classify: VERIFIED, TESTED, MUSE-REPORTED, PARTIAL, UNKNOWN, NOT_RUN, BLOCKED or FAILED.
- For every proposed improvement, state whether implemented or only recommended.
- No false precision, fabricated data, invented test results or unsupported performance claims.

## Required end-of-shift report
Publish exactly one consolidated report at REPORTS/P24-FOOTBALL-INTELLIGENCE-WORKDAY.md through the existing REPORTS-only broker. Include:
1. Actual work windows and activity log.
2. Baseline vs final data coverage/freshness/completeness/quality, with competition/provider/field breakdown where possible.
3. Free sources/adapters used; confirm no new provider, cost or account.
4. Exact code/config files changed, diffs/hashes, backup and rollback.
5. Tests/queries/commands, input snapshots, sample sizes and reproducible results.
6. Model A/B comparison with metrics, calibration and walk-forward methodology; report uncertainty and limitations.
7. Monte Carlo runs and reproducibility, or exact NOT_RUN reasons.
8. Champion fingerprint unchanged and confirmation no production/original DB/ledger mutation.
9. Product workflow defects found and corrected.
10. Bridge collaboration status, including what was actually automatic vs manual.
11. Improvements implemented, improvements only proposed, blockers and next best actions.
12. Verdict PASS/PARTIAL/BLOCKED/FAILED.

A PASS requires at least one material, measurable, reproducible improvement to data quality/coverage or out-of-sample predictive performance, isolated shadow implementation where code changed, no protected-system mutation, and report read-back. If predictive performance does not improve, say so plainly; data-quality improvement alone does not establish predictive accuracy.

PAPER €0 — NO BET — no Champion promotion — no production changes.
