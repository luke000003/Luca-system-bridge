# TASK P10 — G2 CONTROLLED LIVE-HEAD DRY-RUN (NO ACTIVATION)

- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Repository: luke000003/Luca-system-bridge
- Branch: bridge/p01-operationalization
- Authorization: Luca explicitly authorized G2 only.
- Mode: PAPER €0 / one manually invoked dry-run / hook DISABLED / G3 NOT AUTHORIZED

## Objective

Run one controlled, manually invoked dry-run of the hardened bridge detector against the current public GitHub branch HEAD, to validate read-only discovery and state-machine decisions using the real public repository metadata and synthetic/local state. This is NOT activation and NOT a live polling cycle.

## Authorized actions

1. Read P08 and P09 reports, the P09 task, and the hardened draft source/tests in the private workspace.
2. Verify installed hook bridge-github-task-watch remains enabled=false and do not alter its registry entry.
3. Recompute and record hashes for installed hook and hardened staging draft before execution.
4. Execute the hardened detector exactly once in explicit DRY_RUN mode against the public branch bridge/p01-operationalization.
5. Read-only fetch current HEAD and commit metadata. Enumerate the commit range using a synthetic last_ack fixture chosen to exercise bounded commit enumeration and path filtering, without writing any state.
6. If a safe synthetic fixture cannot be combined with the live public HEAD without changing state, separate the test into: (a) one live read-only HEAD snapshot; (b) offline synthetic commit-range fixtures. Do not fabricate live intermediate commits.
7. Validate that only TASKS/*.md additions/updates are candidates; REPORTS/PATCHES/docs and commit messages alone do not trigger. Validate strict READY parsing and governance checks using synthetic fixtures.
8. Verify duplicate suppression, overflow retention, PENDING replay, ACK ordering, UNKNOWN reconciliation, and no state mutation in DRY_RUN.
9. Record exact API endpoints/operations used, timestamps, current HEAD, fixture boundaries, command lines, exit codes, stdout/stderr summaries, and state-file before/after hashes or explicit absence.
10. Publish one sanitized report at REPORTS/P10-G2-CONTROLLED-DRY-RUN.md using one push_files operation if available. The publication itself is the only permitted GitHub write and requires the normal single human approval.
11. Read back the report and record commit, parent, blob, and verified content.

## Explicit prohibitions

- Do NOT enable, install, replace, run as a daemon, or schedule bridge-github-task-watch.
- Do NOT activate polling, hooks, cron, scheduled tasks, webhooks, GitHub Actions, or background processes.
- Do NOT write any hook state, seed last_seen/last_ack, create live state files, or mutate the active registry.
- Do NOT send a worker wake or execute any discovered task.
- Do NOT change Muse/GitHub permissions, connector grants, approval defaults, branch protection, repository visibility, or account settings.
- Do NOT select persistent Allow / Always Allow / Trust.
- Do NOT create/request/store credentials, tokens, cookies, secrets, or authentication state.
- Do NOT incur costs or add paid services/providers/hosting.
- Do NOT edit main or bridge/setup; do not merge.
- Do NOT access or modify LUCA SYSTEM production data, Champion, history, databases, odds, ledger, or betting systems.
- No bookmaker access, scraping, betting, money movement, or external side effects.
- No writes outside REPORTS/ and PATCHES/ on bridge/p01-operationalization.
- No G3 enablement. This task grants G2 only.

## Acceptance criteria

- Hook remains DISABLED and registry unchanged.
- Exactly one manually invoked DRY_RUN; no recurring process.
- Real public HEAD read is recorded accurately; synthetic fixtures clearly labeled.
- No live state mutation; before/after state evidence recorded.
- All dry-run decisions and tests are reproducible and classified as live-read evidence or synthetic evidence.
- No task wake or worker execution occurs.
- Report is published once, read back, and commit chain recorded.
- Verdict uses VERIFIED / PARTIAL / UNKNOWN / BLOCKED / NOT_RUN / FAILED.
- G3 remains NOT AUTHORIZED.

## Required report sections

1. Executive result and authorization boundary.
2. Hook enabled state and registry evidence before/after.
3. Installed and staging code hashes.
4. Live public HEAD snapshot and exact read-only operations.
5. Synthetic commit-range fixtures and path/READY/governance decisions.
6. State-file before/after evidence and no-mutation proof.
7. Test commands, results, exit codes, and evidence classification.
8. Any limitations or NOT_RUN checks.
9. Publication commit, parent, blob, read-back.
10. Explicit actions NOT performed.

## Stop conditions

Stop and report BLOCKED if DRY_RUN cannot be proven side-effect-free, if any live state write or worker wake is required, if the hook is enabled, or if any permission/configuration change is needed. Do not broaden scope. Await Luca's explicit decision.

Final target: one verified read-only G2 dry-run. Hook remains DISABLED. G3 NOT AUTHORIZED.
