# SKILL: REFACTOR-SAFE

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 2.0 — 2026-12-31

## Purpose

Restructure code without changing observable behavior, with proof that input-output
results are identical before and after and that the existing suite still passes.

## When to use

- The packet explicitly says behavior must not change.
- The target has tests or there is a deterministic way to compare outputs.

Do not use for: behavior changes, bug fixes, dependency upgrades, public API changes,
DB/ledger/production modules, or files outside allowed_paths.

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command, regression_command
- definition of "no behavior change" for this module (public functions, return values,
  exceptions, side effects)
- rollback_ref; dependency_policy

## Diagnosis

1. Baseline on base_commit: run test_command and regression_command; save counts and names.
2. Record deterministic comparison values for touched functions with synthetic inputs.
3. Identify the exact structural change wanted and the public surface that must stay equal.

## Procedure

1. Verify worktree clean at base_commit, branch not main.
2. Record the baseline (counts, failing names if any, comparison values).
3. Perform purely structural edits: extract function, rename local variables, split
   module, remove duplication. Keep signatures, exceptions and outputs unchanged.
4. Run test_command and the comparison. Any behavior difference is a stop: revert and mark
   FAILED unless the packet authorizes the change.
5. Confirm no public name, default, exception type or file path observable from outside
   changed. If it did, the skill does not apply; escalate.
6. Two consecutive runs must give the same baseline/after result.
7. Write patch, result, SHA-256 manifest and report.

## Regression tests

- The entire existing suite is the regression suite; no test removed, skipped or weakened.
- Baseline and after counts must match (tests, failures, errors).
- New tests may be added, never to hide a broken existing assertion.

## Dependencies

- Zero new dependencies, no version bump, no lockfile change.
- New dependency needed: do not add it; write BLOCKED with package and version.

## Minimal diff

- Structural edits only: no formatting pass, no rename of public names, no doc rewrite.
- At most 3 files and 150 changed lines; files subset of allowed_paths.

## Forbidden

- Behavior, signature, exception, default or logging change.
- New dependency, new file layout outside allowed_paths, mass formatting changes.
- Touching DB, ledger, Champion, backups, production config, .env.
- Writing outside allowed_paths; main commits; force-push.
- No secret, token, cookie or personal data in patch, tests, logs or reports.
- Football probability, odds, selection or EV logic.

## Gates

- Gate 1 (Luca): accept refactor.
- Gate 2 (Muse): apply after Gate 1 and a green rerun on the target branch.

## Outputs

- PATCHES/PATCH-<mission_id>.md (unified diff, text only)
- TESTS/<mission_id>-result.md (baseline, after, comparison, counts)
- EVIDENCE/<mission_id>.sha256
- REPORTS/SKILL-REFACTOR-SAFE-<mission_id>.md

## Acceptance tests (PASS/FAIL)

- PASS: baseline and after results are identical (counts and covered outputs).
- PASS: test_command exits 0 on base and on the change; no test removed or skipped.
- PASS: regression_command passes with identical counts, two runs identical.
- PASS: no public signature or exception change (checked by diff scan and tests).
- PASS: diff within budget (≤3 files, ≤150 changed lines), files subset of allowed_paths.
- PASS: no new dependency or lockfile change; hashes recompute.
- Any FAIL: FAILED or BLOCKED.

## Rollback

1. Save patch and result files.
2. In the worktree: `git reset --hard <base_commit>`; verify clean status.
3. Rerun test_command on base_commit and confirm original counts.

## Evidence

- base_commit, tool versions, UTC date, test_command and regression_command
- baseline and after counts, comparison result
- patch SHA-256, result SHA-256
- rollback verified: yes/no

## Reproducible report

Header and fields as in SKILLS/README.md v2: mission_id, skill, version 2.0,
base_commit, branch, date UTC, tool versions, commands as argv, exit codes, counts,
changed files and lines, SHA-256 list, rollback verified.
