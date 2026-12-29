# P26 — LUCA SYSTEM PRODUCT DASHBOARD IMPROVEMENT

- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-29 Europe/Rome
- State: READY
- Priority: HIGH
- Mode: PAPER €0 / SHADOW / NO BET
- Required report: `REPORTS/P26-LUCA-SYSTEM-DASHBOARD-IMPROVEMENT.md`
- Parallel dependency: P25 remains active and must complete its scheduled 11:00 proof independently. P26 must not delay, alter, rerun or replace P25.

## Mission
Improve the LUCA SYSTEM product dashboard so it is the reliable operational center for LUCA MATCH INTELLIGENCE and LUCA SYSTEM 2.0. Luca reported on 2026-12-28 that the dashboard appeared broken and showed stale Monte Carlo 20k / training cutoff 2026-12-16 indicators. Corrections were reported with proof expected from the 2026-12-29 11:00 generation, 11:10/11:20 refresh and 11:25 mirror. P26 must improve the dashboard beyond that pending proof, while never presenting stale, missing or unverified data as current.

## Work order

### 0. Preserve P25
- Do not modify P25 task or its report content.
- Do not run or alter the scheduled 11:00 generation, 11:10/11:20 refresh or 11:25 mirror.
- P25 owns validation of those outputs. P26 may consume its verified report/evidence only after publication.
- If the 11:00 proof is not yet available, continue dashboard audit using existing read-only evidence and mark dependent checks BLOCKED/PENDING.

### 1. Discover the actual dashboard source
- Inspect Muse's local project instructions and identify the authoritative dashboard app, source repository, runtime, deployment target and current working tree.
- Do not assume the old `Base44-aifootball` GitHub repository is the active dashboard; its remote may be stale. Verify against local project configuration and recent deployment metadata.
- Establish exact current commit/version, branch, dirty state, active environment and data sources before editing.
- Do not expose secrets, tokens, private URLs or personal data in the report.
- If the authoritative source cannot be identified safely, stop implementation and report the blocker with evidence.

### 2. Audit dashboard correctness (read-only first)
Inspect every operational card, KPI, status, timestamp, chart, table and drill-down used for:
- latest official generation and model fingerprint;
- training data maximum kickoff, data cutoff, freshness and fresh-training merge;
- Monte Carlo iteration count, per-match/per-model coverage, run timestamp and seed/config provenance;
- competition/fixture coverage across the approved 66-competition perimeter;
- data-quality gaps, provider freshness, missingness and unmapped entities;
- six LUCA SYSTEM products, eligibility, diversification, traceability and pricing state;
- calibration and walk-forward validation, sample sizes and uncertainty;
- PAPER €0 / SHADOW / NO BET and all blocked/unknown states.

For each displayed value, trace UI -> API/query -> source record -> timestamp/version. Record whether it is LIVE, CACHED, STALE, UNKNOWN, PARTIAL, NOT_RUN or VERIFIED. Check timezone conversion (Europe/Rome vs UTC), null handling, stale cache fallback, empty states, loading/errors, inconsistent totals and hard-coded demo values.

### 3. Implement safe improvements
Only if the authoritative source and safe isolated environment are verified:
- Work on an isolated branch/copy or staging environment, never directly on production.
- Improve visual hierarchy so current operational status and data freshness are immediately clear.
- Show a clear last-updated timestamp and source/run identifier for every critical KPI.
- Show training cutoff and Monte Carlo count with exact provenance; never hard-code "20k" or current dates.
- Add explicit stale/unknown/partial badges and age thresholds based on existing contracts; do not invent thresholds.
- Ensure missing or stale data cannot render as zero, success, current, or healthy.
- Add graceful empty/loading/error states and responsive layout for mobile/tablet/desktop.
- Improve navigation from summary KPIs to evidence/details, without adding unnecessary complexity.
- Preserve existing useful workflows and functionality; make narrow changes only.
- Add/adjust automated tests for timestamp conversion, stale detection, null/empty data, provenance, KPI reconciliation and responsive rendering.
- Provide exact diff, tests, screenshot evidence if available, backup and rollback instructions.

If no isolated copy/staging exists, do not create external infrastructure or deploy. Provide a patch proposal and request approval instead.

### 4. Data and product truth constraints
- The dashboard is a presentation/diagnostic layer; it must not calculate or fabricate model probabilities, odds, EV, selections or betting advice.
- All metrics must come from deterministic engine outputs or source records with provenance.
- No EV, edge, ROI, CLV or profitability claim without verified price/outcome evidence.
- BTTS remains research-only unless its independent calibration gate is passed.
- Preserve all existing canonical LUCA SYSTEM constraints and the 66-competition perimeter.
- Do not let UI polish hide failed, partial or unavailable data.

## Governance / forbidden actions
- PAPER €0 / SHADOW / NO BET.
- No spend, paid services, new providers/accounts, credentials or external infrastructure.
- No production deployment, production config change, live collection schedule change or write to original DB/ledger.
- No Champion promotion or fingerprint change.
- No destructive DB/file operations, retention, vacuum, deletion, compaction or bulk backfill.
- No bookmaker access, scraping, login automation or execution.
- No permissions, secrets, PAT, branch protection, watcher, broker or hook changes.
- No direct write to main. No irreversible or externally visible action.
- Any work beyond isolated staging, including deployment, requires Luca's explicit approval.

## Acceptance criteria
A P26 PASS requires:
1. Authoritative dashboard source and environment identified with exact version/commit.
2. Baseline audit mapping critical UI values to source records and timestamps.
3. At least one material dashboard correctness/usability improvement implemented in isolated staging, or a clear BLOCKED result if staging/source is unavailable.
4. Automated tests pass for all changed behavior; exact diff and rollback documented.
5. Stale/unknown/partial states are visibly distinct and never presented as current/success.
6. KPI values reconcile with their source outputs; timestamps and timezone are correct.
7. P25 scheduled generation remains untouched and independently verifiable.
8. No production/Champion/ledger/original DB mutation, no spend, no new provider.
9. Report published through existing REPORTS-only broker, with expected-parent/idempotency and read-back.

## Required report
Publish exactly one report at `REPORTS/P26-LUCA-SYSTEM-DASHBOARD-IMPROVEMENT.md` and include:
- discovery evidence: authoritative repo/path, environment, commit/version, dirty state;
- baseline dashboard inventory and UI-to-source provenance map;
- stale/incorrect/missing metrics with examples and source timestamps;
- screenshots before/after where possible, sanitized;
- implemented changes vs recommendations only;
- exact files/diff/hashes, backup and rollback;
- test commands and results;
- responsive/accessibility checks;
- P25 dependency status (do not duplicate or claim its proof);
- security/cost/governance checks;
- verdict PASS/PARTIAL/BLOCKED/FAILED and one next best action.

Use the existing REPORTS-only broker. Do not use direct GitHub write fallback. If broker publication fails or status is UNKNOWN, stop and reconcile read-only; never blind-retry.

PAPER €0 — NO BET — no Champion promotion — no production deployment.
