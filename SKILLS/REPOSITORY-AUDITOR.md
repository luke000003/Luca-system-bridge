# SKILL: REPOSITORY-AUDITOR

- Status: PROPOSED
- Mode: supervised Freebuff session only (no headless, no automation)
- Owner: Freebuff (supervised), dispatched by Muse packet
- Version: 2.0 — 2026-12-31

## Purpose

Read-only audit of a repository or branch: structure, tests, dependencies, risks, gaps.
Produces a reproducible report with hashes. It changes no code.

## When to use

- A packet asks for a state census, a code review or a gap list on a branch or worktree.
- Read-only is enough to answer the question.

Do not use for: fixes, refactors, dependency changes, DB/ledger/production inspection.

## Inputs (from the Muse packet)

- mission_id, base_commit, worktree, allowed_paths (report path only), test_command
- regression_command if the packet provides it
- questions the audit must answer; rollback_ref

## Diagnosis

1. Reproduce the current state: base_commit, branch, worktree path, clean status.
2. Establish what is verified today: tests present and their result, dependencies listed,
   gaps and stubs, unverified claims.
3. Each finding keeps status VERIFIED, PARTIAL or UNKNOWN; no inference without evidence.

## Procedure

1. Verify worktree clean at base_commit and branch not main.
2. Capture the tree: files, sizes, recent commits (git log --oneline, last 20).
3. Read the relevant files within the worktree only. Never open .env, keys, databases,
   backups or anything in forbidden_paths. If found, report the path only, not content.
4. Run the exact test_command and regression_command if the packet provides them; record
   result, do not fix.
5. Check for: missing tests, failing tests, stale docs, TODO/FIXME, accidental secrets
   (report path only), large files, unverified claims, dependency drift, lockfiles.
6. Write findings as a table: id, area, finding, evidence (file:line or command output),
   severity, status VERIFIED/PARTIAL/UNKNOWN. No fixes proposed as applied.
7. Write the report, evidence manifest with SHA-256. The only written file is the report
   in allowed_paths.

## Regression tests

- Record which regression tests exist, which fail, which are missing.
- Do not write or run extra tests outside the packet commands.

## Dependencies

- Record declared dependencies, lockfile state and versions found in the worktree.
- Flag drift or unpinned versions as findings; no install, no update.

## Minimal diff

- Code diff: zero. Only the report and evidence files in allowed_paths change.

## Forbidden

- Any change to code, config, tests, branches or history.
- Applying fixes or "quick wins".
- Reading or copying secrets, personal data, DB, ledger, Champion, backups.
- Network calls; installing dependencies.
- Writing outside allowed_paths; main commits; force-push.
- Football probability, odds, selection or EV content.

## Gates

- Gate 1 (Luca): accept report.
- No other gate: the audit changes nothing.

## Outputs

- REPORTS/SKILL-REPOSITORY-AUDITOR-<mission_id>.md (or packet path)
- EVIDENCE/<mission_id>.sha256
- TEST result section inside the report (NOT RUN allowed, with reason)

## Acceptance tests (PASS/FAIL)

- PASS: `git status` shows no code change; diff contains only report/evidence files.
- PASS: every finding has evidence or is marked UNKNOWN.
- PASS: test_command and regression_command results recorded as-is (NOT RUN if absent).
- PASS: no secret content in report; no forbidden path touched.
- PASS: SHA-256 in manifest recomputes from delivered files.
- PASS: report header complete (v2 format); two reruns give the same findings.
- Any FAIL: FAILED or BLOCKED.

## Rollback

1. Delete the report and evidence files created in allowed_paths (list them in the report).
2. Confirm `git status` clean at base_commit.
3. Nothing else to revert.

## Evidence

- base_commit, files created, test result, findings count by status
- report SHA-256
- rollback verified: yes/no

## Reproducible report

Header and fields as in SKILLS/README.md v2: mission_id, skill, version 2.0,
base_commit, branch, date UTC, tool versions, commands as argv, exit codes, counts,
changed files and lines, SHA-256 list, rollback verified.
