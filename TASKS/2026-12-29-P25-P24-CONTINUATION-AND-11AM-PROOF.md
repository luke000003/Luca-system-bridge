# P25 — P24 CONTINUATION / OFFICIAL-GENERATION PROOF

- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-29 Europe/Rome
- State: READY
- Priority: HIGH
- Mode: PAPER €0 / SHADOW / NO BET
- Parent context: P24 task `TASKS/2026-12-29-P24-FULL-PRODUCT-INTELLIGENCE-WORKDAY.md`
- Required output: update the existing `REPORTS/P24-FOOTBALL-INTELLIGENCE-WORKDAY.md` through the REPORTS-only broker; do not create a duplicate P24 report.

## Objective
Continue the incomplete P24 workday with the highest-value pending validation. Do not restart completed analysis, create bridge maintenance work, or spend time producing another plan. The main goal is to establish whether the shadow fresh-training improvement safely reaches the next scheduled official generation, then continue prospective out-of-sample evaluation.

## 1. First action — 11:00 generation proof
At or after 11:00 Europe/Rome on 2026-12-29, inspect the already-scheduled official generation read-only. Do not trigger, rerun, reschedule, or modify any collector or generation job.

Verify and record:
- exact generation/run ID, timestamp, model fingerprint and input snapshot;
- `train_max_kickoff` reaches 2026-12-28;
- `fresh_added` / merge evidence is exactly reconciled against the 451 finished candidates (448 mapped, 3 excluded) or explain any difference;
- unmapped identities remain fail-closed; duplicates, future fixtures and PIT violations are zero;
- generated model output and product counts are internally consistent;
- Champion fingerprint and protected production state remain unchanged.

If the scheduled generation did not run, or evidence is inaccessible, mark NOT_RUN/BLOCKED. Never initiate it manually.

## 2. Continue predictive validation
- Preserve A and B definitions, hyperparameters, cutoffs, seeds and the existing 2026-12-19→28 result set. Do not silently change the experiment.
- Continue chronological prospective collection/evaluation only through already-running authorized processes; read-only inspection.
- Track cumulative unique OOS fixtures and paired log loss, Brier, RPS, calibration, goal MAE/RMSE, with uncertainty.
- Target at least 1,000 unique OOS fixtures before discussing promotion. This is a minimum evidence target, not a guarantee of statistical power or permission to promote.
- No BTTS promotion, EV/edge/ROI/CLV claims, betting selections or prices without separate valid evidence.
- Do not tune on the test set. Any new model candidate must be separately versioned and tested on a future untouched period.

## 3. Independent report-quality reconciliation
Correct or explicitly explain the following before finalizing:
- The P24 report describes activity through approximately 06:05 Europe/Rome, while the report commit timestamp is 04:37:25Z (05:37:25 Europe/Rome). Use actual event/log timestamps; do not retain unsupported future activity.
- Distinguish source-observation time, provider publication time and local ingestion time. Since strict provider-publication PIT is reported as 0/59,583, do not label provider-time PIT complete.
- State clearly that the first-window A/B result is inconclusive: every paired 95% CI includes zero, and B is not demonstrated to outperform A.
- Separate shadow merge verification from proof that the official generation consumed the merge.

## 4. Preservation gates
- PAPER €0 / SHADOW / NO BET.
- No spend, new provider/account, credentials, scraping or login automation.
- No code/config changes, DB writes, backfill, schedule changes, retention, vacuum, deletion, or production/Champion/ledger mutations.
- Read-only inspection of existing generation outputs and logs only.
- If a fix or mutation is required, report the exact proposal and wait for Luca's approval.
- Do not change watcher, broker, permissions, secrets, branch protection or app configuration.

## 5. Reporting
Update the existing P24 report with:
- 11:00 proof or precise NOT_RUN reason;
- exact source paths, timestamps, run IDs and reproducible read-only queries;
- reconciled counts and fingerprints;
- updated cumulative A/B sample and metrics, or NOT_RUN;
- corrections to the report chronology and PIT terminology;
- all blockers and the single next best action.

Publish only via the existing REPORTS-only broker with expected-parent/idempotency/read-back. No direct GitHub report-write fallback. If broker publication fails or status is UNKNOWN, stop and reconcile read-only; never blind-retry.

Verdict must remain PARTIAL/BLOCKED unless every claim is supported. No promotion or production change is authorized.
