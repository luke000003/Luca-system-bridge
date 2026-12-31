# PATCH SKILL-CODE-FREEBUFF-20261231 — supervised code skills (4)

- Task: FREEBUFF — CODICE SUPERVISIONATO SKILL
- Date: 2026-12-31
- Base commit: 7cad206 (bridge/p01-operationalization)
- Branch: skill/freebuff-code-skills-20261231
- Commit: 80acb94f930d80fc19b1e13ea1b337d3f7bb8c8d
- Target files: SKILLS/README.md, SKILLS/PYTHON-ENGINEER-VOLUME.md, SKILLS/TEST-WRITER.md,
  SKILLS/REFACTOR-SAFE.md, SKILLS/REPOSITORY-AUDITOR.md,
  TESTS/test_skill_code_freebuff.py
- Diff (text only, never auto-applied): the unified diff is the commit above against
  base 7cad206. GitHub view: /luke000003/Luca-system-bridge/commit/80acb94f930d80fc19b1e13ea1b337d3f7bb8c8d
- Rationale: define the four supervised code skills with a shared Muse packet contract,
  diff budget, gates, acceptance tests, rollback and hash evidence. No headless,
  no automation, no DB/ledger/production, no secrets, PAPER EUR0.
- Tests: python3 TESTS/test_skill_code_freebuff.py — 8/8 PASS; red check 1 FAIL on broken copy.
- Rollback (exact reverse steps): delete branch skill/freebuff-code-skills-20261231; base 7cad206 unchanged.
- Risks: definitions only, not yet exercised on a real Muse code packet.
