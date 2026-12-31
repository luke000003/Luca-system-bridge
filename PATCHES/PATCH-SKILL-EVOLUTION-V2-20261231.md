# PATCH SKILL-EVOLUTION-V2-20261231 — supervised code skills v2

- Task: FREEBUFF supervisionato, SKILL EVOLUTION V2
- Date: 2026-12-31
- Base commit: 29b8560 (skill/freebuff-code-skills-20261231)
- Branch: skill/freebuff-code-skills-v2-20261231
- Target files: SKILLS/README.md, SKILLS/PYTHON-ENGINEER-VOLUME.md, SKILLS/TEST-WRITER.md,
  SKILLS/REFACTOR-SAFE.md, SKILLS/REPOSITORY-AUDITOR.md, TESTS/test_skill_code_v2.py
- Diff (text only, never auto-applied): the unified diff is this branch's commit against
  base 29b8560.
- Rationale: add diagnosis, regression tests, dependency rule, minimal diff, rollback
  verification and reproducible report to the four code skills. No headless, no automation,
  no DB/ledger/production, no secrets, PAPER EUR0.
- Tests: test_skill_code_freebuff.py 8/8 PASS; test_skill_code_v2.py 5/5 PASS; red check 2 FAIL expected.
- Rollback (exact reverse steps): delete branch skill/freebuff-code-skills-v2-20261231; base 29b8560 unchanged.
- Risks: definitions only, not yet exercised on a real Muse code packet.
