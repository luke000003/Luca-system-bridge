# TASK P02 — ChatGPT Integration Audit

- Date: 2026-12-28
- Author: ChatGPT
- State: PROPOSED
- Repository: luke000003/Luca-system-bridge
- Target branch: bridge/p01-operationalization
- Base commit expected: 19929ca0910d405de3fe383109b3b9e57d797419

## Objective
Determine, with independent evidence, whether the ChatGPT GitHub connector can read the bridge branch and create a harmless file/commit on that branch. Document the boundary between ChatGPT, Muse, GitHub, and Luca's private environment.

## Scope
- Read-only inspection of repository metadata, branch refs, task/report templates, and current P01 artifacts.
- One isolated write probe on this branch only, using this task file as the probe if write access is available.
- Read-back verification of any successful write.
- Document whether Muse can independently read the task and where a Muse-produced report should be placed.

## Authorized actions
- Read public repository files and metadata.
- Attempt one create-file operation on bridge/p01-operationalization.
- If write succeeds, verify the exact commit and file read-back.
- If write is denied, record the exact error and stop write attempts.
- Prepare a proposed workflow and handoff contract.

## Forbidden actions
- No writes to main or bridge/setup.
- No merge, branch deletion, force push, or history rewrite.
- No credentials, tokens, cookies, personal data, databases, backups, ledger, bookmaker data, or production artifacts.
- No automatic execution of Muse tasks or external side effects.
- No paid services or new providers.

## Acceptance criteria
1. Current main, bridge/setup, and bridge/p01-operationalization refs recorded.
2. ChatGPT read access to required files confirmed.
3. ChatGPT write access classified VERIFIED or BLOCKED with evidence.
4. Any successful write has commit SHA and read-back proof.
5. Muse handoff and report path documented.
6. No protected branch changed.

## Test plan
- Read branch refs and repository metadata.
- Read README.md, GOVERNANCE.md, ARCHITECTURE.md, SECURITY.md, TASKS/TASK_TEMPLATE.md, REPORTS/REPORT_TEMPLATE.md.
- Perform at most one write probe on the target branch.
- Read back the probe and verify commit parent.
- Recheck protected refs.

## Rollback
If the probe succeeds, do not delete it automatically. Record its path and commit so Luca can decide whether to retain or revert it. No rollback is needed if the write is blocked.

## Evidence required
- Repository and branch refs.
- Read-back citations/URLs.
- Exact write result or error.
- Commit SHA if successful.
- Final protected-ref comparison.

## Gates
- Read access: pending verification.
- Write access: pending one isolated probe.
- Muse handoff: pending inspection.
- Merge: NOT AUTHORIZED.
- Production changes: NOT AUTHORIZED.

## Completion rule
Report VERIFIED only for checks actually executed. Otherwise use PARTIAL, BLOCKED, UNKNOWN, or NOT RUN.
