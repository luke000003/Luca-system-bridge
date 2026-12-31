# SKILL: PYTHON-ENGINEER-VOLUME

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 2.0 — 2026-12-31

## Purpose

Implement or modify a bounded Python change from a Muse packet, keeping the diff small,
the diagnosis explicit and the test suite green.

## When to use

- A packet asks for a Python patch with known files and a runnable test command.
- The change fits the diff budget: at most 3 files and 150 changed lines.

Do not use for: new architecture, dependency changes, DB/ledger/production code,
anything outside the worktree, or a change larger than the budget (split it).

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command, regression_command
- objective and acceptance criteria written as observable checks
- failure_repro for bug work; rollback_ref; dependency_policy

## Diagnosis

1. Reproduce first: run failure_repro or the failing test on base_commit.
2. Record expected, actual, exact command, exit code and failing test names.
3. Name the root cause in one sentence with file:line evidence.
4. Not reproducible: BLOCKED, no edit.

## Procedure

1. Verify the worktree is clean at base_commit and the branch is not main. If not, BLOCKED.
2. Re-read the allowed_paths. List the files you will touch. If more than 3, stop and ask
   Muse to split the packet.
3. Write the smallest change that satisfies the acceptance checks. No drive-by edits,
   no reformatting, no new dependency, no new file unless the packet lists it.
4. Run the regression test that failed before (red) and the exact test_command (green).
5. Run regression_command and the repository tests that cover the touched files.
6. If a test fails and the cause is in the change, fix and rerun. After 2 failed
   attempts, stop and mark BLOCKED.
7. Write patch, result, SHA-256 manifest and report in the v2 format (SKILLS/README.md).

## Regression tests

- Bug work: one regression test fails before the fix and passes after.
- Existing tests covering touched files must still pass; none removed or skipped.
- Two consecutive runs give the same result.

## Dependencies

- Zero new dependencies, no version bump, no lockfile change.
- If a dependency seems needed: do not add it; write BLOCKED with package and version.
- Record python, git versions and exact test runner command in the report.

## Minimal diff

- One purpose per patch: fix or restructure, never both.
- At most 3 files and 150 changed lines; files subset of allowed_paths.

## Forbidden

- Shell string interpolation in commands; only exact argv from the packet.
- Writing outside allowed_paths or outside the worktree.
- Network, paid API, new dependency, credential use.
- Touching DB, ledger, Champion, protected backups, production config, .env.
- Committing to main, merging, deleting branches, force-push.
- Football probability, odds, selection or EV content.

## Gates

- Gate 1 (Luca): accept the patch.
- Gate 2 (Muse): apply on the target branch only after Gate 1 and a green rerun.
- No gate is implied. A green test is not an approval.

## Outputs

- PATCHES/PATCH-<mission_id>.md (unified diff, text only)
- TESTS/<mission_id>-result.md (command, counts, PASS/FAIL)
- EVIDENCE/<mission_id>.sha256
- REPORTS/SKILL-PYTHON-ENGINEER-<mission_id>.md

## Acceptance tests (PASS/FAIL)

- PASS: test_command exits 0 with 0 failures and 0 errors.
- PASS: regression_command passes; the regression test failed before and passes after.
- PASS: existing related tests still pass; two runs identical.
- PASS: diff within budget (≤3 files, ≤150 changed lines), files subset of allowed_paths.
- PASS: no new dependency in diff; no lockfile change.
- PASS: SHA-256 in evidence recomputes from delivered files.
- PASS: no forbidden path or secret pattern in the diff.
- Any FAIL: state FAILED or BLOCKED. Never soften the state.

## Rollback

1. In the worktree: `git diff` must be the delivered patch; save it.
2. `git checkout -- .` or `git reset --hard <base_commit>` in the worktree only.
3. Verify `git status` clean at base_commit and rerun tests on base.

## Evidence

- base_commit, worktree path and branch, tool versions, UTC date
- exact test_command and regression_command with output summary
- patch SHA-256, test result SHA-256
- rollback verified: yes/no

## Reproducible report

Header and fields as in SKILLS/README.md v2: mission_id, skill, version 2.0,
base_commit, branch, date UTC, tool versions, commands as argv, exit codes, counts,
changed files and lines, SHA-256 list, rollback verified.
