# TASK P07 — MUSE TRIGGER INTEGRATION: FINAL FEASIBILITY & SAFE PREPARATION

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Mode: PAPER €0 / isolated staging / no automation activation

## Objective

Determine the shortest safe path to a real ChatGPT -> GitHub task -> Muse execution -> GitHub report -> ChatGPT verification loop. Resolve the remaining trigger gap with evidence, not assumptions. Prepare an implementation only if it can remain disabled and isolated.

## Context to preserve

- P03 found scheduled tasks and hooks in Muse, but no verified native GitHub webhook or GitHub Actions -> Muse wake path.
- P04 reports a disabled-by-default local hook draft in the private Muse workspace; its hashes and 10/10 synthetic tests were Muse-reported, not independently run by ChatGPT.
- P05 found no observed repo/branch/path-scoped persistent GitHub write approval.
- P06 verified the multi-file push_files capability and the one-approval-per-publication workflow; its 13/13 synthetic tests and private helper hashes are Muse-reported.
- ChatGPT can create/read GitHub tasks and verify published reports. No automatic Muse trigger or autonomous ChatGPT polling has been verified.
- Keep one human approval per GitHub publication. Never optimize toward zero approvals by widening permissions.

## Authorized scope

1. Read GOVERNANCE.md, ARCHITECTURE.md, SECURITY.md, P03, P04, P05, P06 and the P06 task/report.
2. Inspect the existing private-workspace hook draft and test files, if still present. Recompute their hashes and run their documented local synthetic tests; report missing files or changed hashes honestly.
3. Build an evidence matrix for each possible trigger path:
   - Muse-native scheduled task polling the public bridge branch;
   - Muse hook polling the public bridge branch and waking the agent;
   - native GitHub webhook to Muse;
   - GitHub Actions to Muse;
   - connector notifications or other documented native trigger.
4. For each path, establish exact supported capability, required permissions/secrets, operational constraints, costs, reliability risks, and whether it can be disabled/revoked. Distinguish documented, directly observed, tested, inferred, and unknown.
5. Inspect current Muse hook/schedule registry read-only. Confirm whether any bridge trigger exists and whether existing hooks/schedules changed. Do not edit them.
6. Prepare a final recommended architecture and a step-by-step activation plan, including explicit Luca approval gates, rollback, duplicate suppression, stale-task handling, lease/timeout, UNKNOWN recovery, audit logging, and read-back.
7. If and only if a safe local preparation is possible without changing any active registry or settings, prepare/update an isolated disabled draft and synthetic tests. Hard-code disabled state; no network, subprocess, credentials, or writes in dry-run.
8. Prepare a zero-cost manual fallback workflow that preserves P06 batching if no safe trigger is supported.
9. Publish one sanitized report at REPORTS/P07-MUSE-TRIGGER-INTEGRATION-FINAL-FEASIBILITY.md using one multi-file push_files operation if available. Do not claim a batch if not supported.
10. Read back the report and record commit, parent, blob, and evidence.

## Explicit prohibitions

- Do NOT enable, install, schedule, run, or activate any hook, polling loop, cron, scheduled task, webhook, GitHub Action, background process, or autonomous trigger.
- Do NOT create or modify any active hook/schedule registry entry.
- Do NOT change Muse/GitHub permissions, connector grants, approval defaults, branch protection, repository visibility, account settings, or access scope.
- Do NOT select persistent Allow / Always Allow / Trust.
- Do NOT create, request, expose, or store credentials, tokens, cookies, secrets, or authentication state.
- Do NOT add paid services, providers, external hosting, or incur costs.
- Do NOT edit main or bridge/setup; do not merge.
- Do NOT access, modify, move, delete, or promote LUCA SYSTEM production data, Champion, historical records, databases, odds, ledger, or betting systems.
- No bookmaker access, scraping, betting, or money movement.
- No writes outside REPORTS/ and PATCHES/ on bridge/p01-operationalization.

## Acceptance criteria

- P03/P04/P05/P06 evidence reconciled with current workspace and GitHub state.
- Existing P04 hook hashes independently recomputed locally if files are present.
- Trigger options classified VERIFIED / REPORTED / UNKNOWN / NOT_SUPPORTED with evidence.
- No active trigger or registry change.
- A concrete recommendation identifies whether the next step requires a Luca decision or is technically blocked.
- A manual fallback is fully specified.
- Report is published once, read back, and linked to its commit chain.
- Final verdict uses VERIFIED / PARTIAL / UNKNOWN / BLOCKED / NOT_RUN / FAILED.
- All claims distinguish Muse-reported tests from tests rerun during P07.

## Required report sections

1. Executive verdict.
2. Prior evidence reconciliation P03-P06.
3. Current hook/helper file presence and recomputed hashes.
4. Trigger-path comparison matrix.
5. Permissions, secrets, cost, reliability, revocation and security analysis.
6. Current registry read-only inspection.
7. Recommended target architecture and activation gates.
8. Disabled draft/test results, if safely prepared.
9. Manual fallback procedure.
10. Publication commit, parent, blob, read-back.
11. Actions explicitly NOT performed.

## Stop conditions

Stop and report BLOCKED if any step requires a permission expansion, secret, paid service, active registry change, trigger activation, protected-project access, or out-of-scope write. Do not request or perform those changes automatically. Await Luca's explicit decision.

Final target: a verified, zero-cost, least-privilege route to future ChatGPT/Muse collaboration, with activation remaining a separate explicit Luca decision.
