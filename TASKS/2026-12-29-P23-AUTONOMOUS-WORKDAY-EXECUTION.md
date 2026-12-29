# P23 — AUTONOMOUS WORKDAY EXECUTION & IMPROVEMENT REPORT

- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- Date: 2026-12-29 (Europe/Rome)
- State: READY
- Priority: HIGH
- Mode: PAPER €0 / SHADOW / NO BET
- Required final artifact: REPORTS/P23-AUTONOMOUS-WORKDAY-REPORT.md

## Mission

From automatic receipt of this READY task until Luca's end-of-shift review today, work autonomously on the existing Luca-system-bridge collaboration workflow and deliver a factual end-of-day report showing:
1. work actually completed;
2. measurable improvements made;
3. evidence and verification for each change;
4. unresolved blockers and risks;
5. the next highest-value action.

Do not claim continuous work if the runtime is event-driven or unavailable. Record actual execution windows, poll/wake events and timestamps. Do not fabricate activity between runs.

## First actions — mandatory

1. Read the current branch HEAD and this exact task commit. Confirm parent/expected-parent and deduplication state.
2. Consume this task through the existing automatic watcher. Do not ask Luca to forward it manually. Record exact delivery evidence tying the wake/receipt to this task commit.
3. Reconcile P22 report and REPORTS/PROTOCOL-V2-ACTIVATION.md. Treat their claims as reports until independently verified.
4. Verify the P22 fix (git ls-remote polling instead of REST API) using a fresh, clean READY task event: this P23 task itself. Do not re-run the old P22 task or create duplicate work.
5. Verify the broker's REPORTS/*.md allowlist and publish/read-back path only using this task's required report. Do not use direct GitHub write fallback.

## Authorized work scope

Within the existing local Muse workspace and existing bridge configuration only:
- inspect persistent Muse instructions and determine whether the collaboration protocol V2.0 is actually installed and survives a new session/restart;
- if the protocol is not installed and an already-supported persistent-instructions mechanism exists, make a minimal additive change only, preserve a backup/export of the previous instructions, and verify persistence after a fresh session/reload;
- if no supported persistence mechanism exists, do not invent one; document the exact limitation and provide the smallest actionable manual setup;
- inspect the watcher/broker implementation and improve only clearly evidenced, low-risk defects directly related to automatic task receipt, deduplication, safe report publication, or truthful status reporting;
- any code/config change must be minimal, reversible, locally backed up, tested, and documented with exact file paths, hashes, before/after behavior, and rollback instructions;
- run focused tests for changed behavior and report exact commands/results. Do not rerun already-passed test suites without a specific reason;
- maintain a concise work log during the workday and consolidate it into the final report.

## Explicitly prohibited

- No spending, purchases, paid services, new providers, or external infrastructure.
- No credentials, PATs, keys, tokens, cookies, secrets, or vault contents may be read, printed, copied, rotated, created, or changed.
- No changes to GitHub permissions, app installation, repository visibility, branch protection, webhook permissions, or account settings.
- No changes to main, Champion, production, betting engines, databases, ledger, historical records, bookmaker access, or real-money execution.
- No scraping, CAPTCHA/MFA/antifraud bypass, bookmaker login, or bet placement.
- No changes to watcher interval or enabling/disabling hooks. Existing watcher configuration is read-only.
- No publication outside REPORTS/*.md through the broker. No direct GitHub write fallback.
- No destructive cleanup, deletion, broad refactor, dependency upgrade, or unrelated project work.
- Do not claim automatic receipt, persistent protocol activation, successful publication, or test success without direct evidence.

## Autonomy and decision rules

- Proceed without asking Luca for routine, reversible, in-scope decisions.
- Stop and report BLOCKED before any action outside this authorization.
- On ambiguous write/commit outcomes, mark UNKNOWN and perform read-back reconciliation only; never blindly retry.
- Separate VERIFIED, TESTED, MUSE-REPORTED, PARTIAL, UNKNOWN, NOT_RUN, BLOCKED, and FAILED.
- Distinguish an improvement implemented from an improvement merely recommended.
- Prioritize one meaningful verified improvement over many speculative changes.
- If the automatic watcher does not receive this exact task, do not manually consume it or claim success. Report the failure through the permitted channel only if the existing broker can do so without bypass.

## End-of-shift deliverable

Publish exactly one sanitized report at:
REPORTS/P23-AUTONOMOUS-WORKDAY-REPORT.md

The report must include:
- task commit SHA, parent SHA, automatic receipt timestamp and evidence;
- actual work windows and activity log (no invented continuous activity);
- P22/P22-fix verification outcome;
- protocol V2.0 persistent-installation status and evidence;
- each change: rationale, files, before/after, hashes, tests, rollback;
- broker allowlist decision, publication commit SHA, report read-back result, approval-card status;
- measurable improvements and what remains unchanged;
- unresolved issues, risks, and exact blockers;
- concise end-of-shift summary: completed / improved / not completed / next action;
- verdict PASS, PARTIAL, BLOCKED, or FAILED.

If work remains in progress at the end-of-shift cutoff, publish a truthful PARTIAL report with completed evidence and remaining work. Do not wait indefinitely or fabricate completion.

## Acceptance criteria

PASS only if this exact task is automatically received without Luca forwarding it, at least one authorized improvement or persistent protocol installation is completed and independently verified, and the final report is published through the existing REPORTS-only broker and read back.
Otherwise use PARTIAL/BLOCKED/FAILED with precise evidence.

PAPER €0 — NO BET — preserve all protected systems and historical data.
