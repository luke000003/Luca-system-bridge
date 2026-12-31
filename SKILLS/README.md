# Code skills v2 — supervised Freebuff session (PAPER EUR0)

Status: PROPOSED. Scope: supervised sessions only. These skills are never run headless,
never scheduled and never routed autonomously. Luca is present and decides every gate.

Version 2.0 — 2026-12-31. Supersedes version 1.0 of 2026-12-31.

Skills:
- Python Engineer Volume (`PYTHON-ENGINEER-VOLUME.md`)
- Test Writer (`TEST-WRITER.md`)
- Refactor Safe (`REFACTOR-SAFE.md`)
- Repository Auditor (`REPOSITORY-AUDITOR.md`)

## Common contract

Every execution starts from a packet prepared by Muse. No packet, no work: state BLOCKED.

Required packet fields:
- mission_id (unique, no reuse)
- base_commit (40-char SHA on an existing branch)
- worktree (isolated path and branch; never main)
- allowed_paths (whitelist; write outside is forbidden)
- test_command (exact argv, no shell interpolation)
- regression_command (exact argv for the regression suite; may equal test_command)
- failure_repro (reproducible command and expected vs actual output, for bug work)
- time_box_minutes
- forbidden_paths (always includes protected backups, ledger, production config, .env)
- expected_outputs
- rollback_ref (commit or tag to return to)
- dependency_policy (default: no new dependency; anything else needs Luca's separate gate)

Global rules for all four skills:
- One packet at a time, one agent at a time, serial writes.
- Small diff: at most 3 files and 150 changed lines in total (+ and - counted together).
  Larger change is split into more packets by Muse.
- No new dependency by default. A needed dependency is a BLOCKED item for Luca, not an edit.
- No network call, no paid service, no API key.
- No database, ledger, Champion, backup, scheduler, production config change.
- No secret, token, cookie or personal data in patch, tests, logs or reports.
- No football probability, odds, selection or EV content.
- Tests must be executed; PARTIAL, BLOCKED, UNKNOWN and FAILED are never reported as PASS.
- Rollback is exact and verified. Any doubt: stop, write BLOCKED, ask Luca.

## Diagnosis first

Before editing, reproduce the problem from the packet:
1. Record expected behavior, actual behavior, exact command, exit code and failing test names.
2. State the suspected root cause in one sentence with file:line evidence.
3. If the problem cannot be reproduced, state BLOCKED and do not edit.
4. No fix without a diagnosis in the report.

## Regression tests

- Bug work: add or identify one regression test that fails before the fix and passes after.
- Refactor work: the entire existing suite is the regression suite; no test removed or skipped.
- Audit work: record which regression tests exist, which fail and which are missing; run none extra.
- Two consecutive runs must give the same result (fixed seed, no clock, no network).

## Dependencies

- Default: zero new dependencies, no version bump, no lockfile change.
- If a dependency seems needed: do not add it; write BLOCKED with the reason and the exact
  package/version, and wait for a separate gate from Luca.
- Verify the environment: record python version, git version and the test runner command.

## Minimal diff

- One purpose per patch: fix or restructure, never both.
- No formatting passes, no renaming sprees, no drive-by docs edits.
- Touch only files listed in allowed_paths; at most 3 files, at most 150 changed lines.
- If the minimal fix exceeds the budget, stop and ask Muse to split the packet.

## Rollback

- Record before/after checksums of touched files and test counts at base_commit.
- Exact commands in the worktree only: `git reset --hard <base_commit>` or `git revert <sha>`.
- Verify: clean `git status`, and the base suite gives its original result.
- Rollback verified: yes/no in the report.

## Reproducible report

Every report has this header, machine-checkable:
- mission_id, skill, version (2.0), base_commit, branch, worktree path
- date in UTC, tool versions (python, git), exact commands as argv
- exit codes and PASS/FAIL counts for test_command and regression_command
- changed files count and changed lines count
- SHA-256 of each delivered file
- rollback verified: yes/no

Two reruns on the same base_commit must give the same PASS/FAIL outcome.

## Output format (every skill)

- PATCH: unified diff text, never auto-applied (PATCHES/PATCH-<mission_id>.md)
- TEST: command, result lines, PASS/FAIL counts (TESTS/<mission_id>-result.md)
- HASH: SHA-256 of each delivered file (EVIDENCE/<mission_id>.sha256)
- REPORT: state VERIFIED / PARTIAL / BLOCKED / FAILED, open risks, rollback steps (REPORTS/)
