# SKILL: TEST-WRITER

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 1.0 — 2026-12-31

## Purpose

Write deterministic tests that prove a packet's acceptance criteria, using synthetic
fixtures only, and prove the tests actually fail when the behavior breaks.

## When to use

- A packet defines an observable behavior and needs tests, or the change needs tests
  before and after.
- The module is testable without network, DB or production data.

Do not use for: production data fixtures, performance benchmarks on live systems,
football probability or odds logic.

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command, rollback_ref
- acceptance criteria as checkable statements
- target module paths and existing test layout

## Procedure

1. Verify worktree clean at base_commit, branch not main.
2. Read the target code and existing tests. Reuse the project's test framework and style.
3. Write the smallest set of tests that maps one-to-one to the acceptance criteria.
   One behavior per test, explicit expected values, fixed seed, no sleep, no network.
4. Red check: run the new tests against a deliberately broken copy (temporary mutant or
   stub, reverted before delivery) and record that they fail for the right reason.
5. Green check: run the tests on the unchanged code and record the result. If a new test
   fails on the correct code, fix the test, not the code.
6. Run the exact test_command from the packet and capture output.
7. Write patch, result, SHA-256 manifest and report.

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
- PASS: tests use memory-only synthetic fixtures; no forbidden pattern in diff.
- Any FAIL: FAILED or BLOCKED.

## Rollback

1. Save the patch and result files.
2. In the worktree: `git reset --hard <base_commit>`; confirm clean status.
3. Confirm the test suite at base_commit still has its original result.

## Evidence

- base_commit, test_command, red and green outputs (counts and failing names)
- patch SHA-256, result SHA-256
- rollback verified: yes/no
