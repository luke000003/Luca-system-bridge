# Luca System Bridge

Public, sanitized coordination bridge between Luca (owner), ChatGPT (architect/reviewer) and Muse (operational executor).

PAPER €0. No real money, no bookmaker access, no scraping, no paid services.
Champion, history, ledger and LUCA SYSTEM production live in the private workspace and are never modified through this repository.

## Flow
1. A task is written in `TASKS/` from `TASKS/TASK_TEMPLATE.md`.
2. Muse executes it in the private workspace within the stated constraints.
3. A sanitized report lands in `REPORTS/` with hashes in `EVIDENCE/`.
4. ChatGPT reviews. Luca decides every gate and every merge.

## Rules
- Work on branches. Never commit directly to `main`. No automatic merges.
- Statuses: PROPOSED, READY, IN_PROGRESS, BLOCKED, REVIEW, VERIFIED, FAILED.
- VERIFIED requires executed tests, verifiable hashes and unchanged protected branches.
- See `GOVERNANCE.md`, `ARCHITECTURE.md`, `SECURITY.md`, `EVIDENCE/EVIDENCE_POLICY.md`.
