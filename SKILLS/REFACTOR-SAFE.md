# SKILL: REFACTOR-SAFE

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 1.0 — 2026-12-31

## Purpose

Restructure code without changing observable behavior, with proof that input-output
results are identical before and after.

## When to use

- The packet explicitly says behavior must not change.
- The target has tests or there is a deterministic way to compare outputs.

Do not use for: behavior changes, bug fixes, dependency upgrades, public API changes,
DB/ledger/production modules, or files outside allowed_paths.

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command, rollback_ref
- definition of "no behavior change" for this module (public functions, return values,
  exceptions, side effects)

## Procedure

1. Verify worktree clean at base_commit, branch not main.
2. Record a baseline: run test_command at base_commit and save counts. For the touched
   functions, record deterministic before/after comparison values with synthetic inputs
   where useful.
3. Perform purely structural edits: extract function, rename local variables, split
   module, remove duplication. Keep signatures, exceptions and outputs unchanged.
4. Run test_command and the comparison. Any behavior difference is a stop: revert and mark
   FAILED unless the packet authorizes the change.
5. Confirm no public name, default, exception type or file path observable from outside
   changed. If it did, the skill does not apply; escalate.
6. Write patch, result, SHA-256 manifest and report.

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
- PASS: no public signature or exception change (checked by diff scan and tests).
- PASS: diff within budget (≤3 files, ≤150 changed lines), files subset of allowed_paths.
- PASS: no forbidden pattern in diff; evidence hashes recompute.
- Any FAIL: FAILED or BLOCKED.

## Rollback

1. Save patch and result files.
2. In the worktree: `git reset --hard <base_commit>`; verify clean status.
3. Rerun test_command on base_commit and confirm original counts.

## Evidence

- base_commit, test_command, baseline and after counts, comparison result
- patch SHA-256, result SHA-256
- rollback verified: yes/no
