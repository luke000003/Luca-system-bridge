# SKILL: PYTHON-ENGINEER-VOLUME

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 1.0 — 2026-12-31

## Purpose

Implement or modify a bounded Python change from a Muse packet, keeping the diff small
and the test suite green.

## When to use

- A packet asks for a Python patch with known files and a runnable test command.
- The change fits the diff budget: at most 3 files and 150 changed lines.

Do not use for: new architecture, dependency changes, DB/ledger/production code,
anything outside the worktree, or a change larger than the budget (split it).

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths, test_command
- objective and acceptance criteria written as observable checks
- rollback_ref

## Procedure

1. Verify the worktree is clean at base_commit and the branch is not main. If not, BLOCKED.
2. Re-read the allowed_paths. List the files you will touch. If more than 3, stop and ask
   Muse to split the packet.
3. Write the smallest change that satisfies the acceptance checks. No drive-by edits,
   no reformatting, no new dependency, no new file unless the packet lists it.
4. Run the exact test_command from the packet. Capture the full output.
5. Run the repository's existing tests that cover the touched files.
6. If a test fails and the cause is in the change, fix and rerun. After 2 failed
   attempts, stop and mark BLOCKED.
7. Write the patch, the test result, the SHA-256 manifest and the report in the format
   in SKILLS/README.md.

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
- PASS: existing related tests still pass.
- PASS: diff within budget (≤3 files, ≤150 changed lines), files subset of allowed_paths.
- PASS: SHA-256 in evidence recomputes from delivered files.
- PASS: no forbidden path or secret pattern in the diff.
- Any FAIL: state FAILED or BLOCKED. Never soften the state.

## Rollback

1. In the worktree: `git diff` must be the delivered patch; save it.
2. `git checkout -- .` or `git reset --hard <base_commit>` in the worktree only.
3. Verify `git status` clean at base_commit and rerun tests on base.

## Evidence

- base_commit, worktree path and branch
- exact test_command and its output summary
- patch SHA-256, test result SHA-256
- rollback verified: yes/no
