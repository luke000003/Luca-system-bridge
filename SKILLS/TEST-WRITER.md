# SKILL: TEST-WRITER

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 2.0 — 2026-12-31

## Purpose

Write deterministic tests that prove a packet's acceptance criteria, using synthetic
fixtures only, and prove the tests actually fail when the behavior breaks. Includes a
regression test for each fixed defect.

## When to use

- A packet defines an observable behavior and needs tests, or the change needs tests
  before and after.
- The module is testable without network, DB or production data.

Do not use for: production data fixtures, performance benchmarks on live systems,
football probability or odds logic.

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command, regression_command
- acceptance criteria as checkable statements, failure_repro for bugs
- target module paths and existing test layout; rollback_ref

## Diagnosis

1. Reproduce the defect or gap on base_commit with the packet command.
2. Record which criterion has no test today and which test fails today.
3. Record the coverage map: criterion to test name. Any criterion without a test is a gap.

## Procedure

1. Verify worktree clean at base_commit, branch not main.
2. Read the target code and existing tests. Reuse the project's test framework and style.
3. Write the smallest set of tests that maps one-to-one to the acceptance criteria.
   One behavior per test, explicit expected values, fixed seed, no sleep, no network.
4. Red check: run the new tests against a deliberately broken copy (temporary mutant or
   stub, reverted before delivery) and record that they fail for the right reason.
5. Green check: run the tests on the unchanged code and record the result. If a new test
   fails on the correct code, fix the test, not the code.
6. Run the exact test_command and regression_command from the packet and capture output.
7. Write patch, result, SHA-256 manifest and report.

## Regression tests

- Bug work: include one regression test reproducing the defect; it must fail before the fix.
- Existing tests must stay: none removed, renamed away or skipped.
- Determinism: two runs identical; no clock, no random without seed, no ordering assumption.

## Dependencies

- Use the standard library and the project's existing test runner only.
- No new test dependency, no plugin, no network mock library install: ask Luca via BLOCKED.
- Record python, git versions and runner command.

## Minimal diff

- Tests only unless the packet says otherwise. No production code edit to force a pass.
- At most 3 files and 150 changed lines; files subset of allowed_paths.

## Forbidden

- Fixtures from real datasets, DB extracts, ledger rows, personal data, credentials.
- Network calls, clock dependence, random without seed, ordering assumptions.
- Editing production code to make a test pass.
- Writing outside allowed_paths; committing to main; force-push.
- No secret, token, cookie or personal data in fixtures, tests or logs.
- Football probability, odds, selection or EV tests.

## Gates

- Gate 1 (Luca): accept tests.
- Gate 2 (Muse): file them on the target branch after Gate 1.

## Outputs

- PATCHES/PATCH-<mission_id>.md (tests only, unless packet says otherwise)
- TESTS/<mission_id>-result.md (red check, green check, command, counts)
- EVIDENCE/<mission_id>.sha256
- REPORTS/SKILL-TEST-WRITER-<mission_id>.md

## Acceptance tests (PASS/FAIL)

- PASS: each acceptance criterion has at least one test naming it.
- PASS: new tests are deterministic: two consecutive runs give the same result.
- PASS: red check fails on the broken copy for the expected assertion.
- PASS: green check and test_command exit 0 with 0 failures and 0 errors.
- PASS: regression_command passes; regression test failed before and passes after.
- PASS: tests use memory-only synthetic fixtures; no forbidden pattern in diff.
- PASS: no new dependency; SHA-256 recomputes.
- Any FAIL: FAILED or BLOCKED.

## Rollback

1. Save the patch and result files.
2. In the worktree: `git reset --hard <base_commit>`; confirm clean status.
3. Confirm the test suite at base_commit still has its original result.

## Evidence

- base_commit, tool versions, UTC date, test_command and regression_command
- red and green outputs (counts and failing names)
- patch SHA-256, result SHA-256
- rollback verified: yes/no

## Reproducible report

Header and fields as in SKILLS/README.md v2: mission_id, skill, version 2.0,
base_commit, branch, date UTC, tool versions, commands as argv, exit codes, counts,
changed files and lines, SHA-256 list, rollback verified.
