# Integration Contract

## Purpose
Define safe boundaries for coordinating ChatGPT, Codex, and Muse through this repository. A repository connection is not an authorization to access unrelated systems.

## Independent identities and permissions
- ChatGPT GitHub connector: its own GitHub App/user authorization and repository scope.
- Codex: its own connected GitHub account, workspace, sandbox, and repository permissions.
- Muse: its own tools, credentials, browser/session, and explicitly granted permissions.

Verify each actor separately. Never infer Codex or Muse access from a successful ChatGPT connector operation.

## Required handshake
Each actor must be able to:
1. Identify the repository and authenticated identity without exposing credentials.
2. Read the selected branch and a known file.
3. Create a uniquely named test file on an isolated branch.
4. Commit/push the file and read it back.
5. Report branch, commit SHA, file path, timestamp, and evidence URL.

Luca reviews and may remove test artifacts after verification. Do not test by writing to `main`.

## Task handoff
Use a task file in `TASKS/` as the canonical scope. The task must include owner, requester, objective, allowed actions, prohibited actions, acceptance criteria, and stop conditions. Agents should report progress through commits and sanitized report files, not through shared secrets.

## No credential exchange
- Do not place personal access tokens, OAuth tokens, API keys, passwords, cookies, or session exports in this repository.
- Do not ask Luca to paste credentials into chat or files.
- Use only official connection and authorization flows provided by each product.
- Do not create a shared long-lived credential as a shortcut.

## Current verified state
The ChatGPT GitHub connector completed a branch creation, commit, push, and read-back test on `codex/bridge-bootstrap-2026-12-28`. This does not verify Codex or Muse. Their handshakes remain separate pending tests.

## Production boundary
No production deployment, bookmaker access, betting action, database/ledger access, or modification of Champion/history/production LUCA SYSTEM is authorized by this contract.
