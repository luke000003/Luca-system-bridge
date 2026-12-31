# Code skills — supervised Freebuff session (PAPER EUR0)

Status: PROPOSED. Scope: supervised sessions only. These skills are never run headless,
never scheduled and never routed autonomously. Luca is present and decides every gate.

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
- time_box_minutes
- forbidden_paths (always includes protected backups, ledger, production config, .env)
- expected_outputs
- rollback_ref (commit or tag to return to)

Global rules for all four skills:
- One packet at a time, one agent at a time, serial writes.
- Small diff: at most 3 files and 150 changed lines in total (+ and - counted together).
  Larger change is split into more packets by Muse.
- No new dependency, no network call, no paid service, no API key.
- No database, ledger, Champion, backup, scheduler, production config change.
- No secret, token, cookie or personal data in patch, tests, logs or reports.
- No football probability, odds, selection or EV content.
- Tests must be executed; PARTIAL, BLOCKED, UNKNOWN and FAILED are never reported as PASS.
- Rollback is exact and reversible. Any doubt: stop, write BLOCKED, ask Luca.

## Output format (every skill)

- PATCH: unified diff text, never auto-applied (PATCHES/PATCH-<mission_id>.md)
- TEST: command, result lines, PASS/FAIL counts (TESTS/<mission_id>-result.md)
- HASH: SHA-256 of each delivered file (EVIDENCE/<mission_id>.sha256)
- REPORT: state VERIFIED / PARTIAL / BLOCKED / FAILED, open risks, rollback steps (REPORTS/)
