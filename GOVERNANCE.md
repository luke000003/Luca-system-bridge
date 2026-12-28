# Bridge Governance

## Purpose
This repository is the sanitized coordination layer for Luca, ChatGPT, Codex, and Muse. It is not a production runtime or a store for operational data.

## Authority
- Luca is repository owner and final approver for scope, risk, and production changes.
- ChatGPT coordinates analysis, specifications, reviews, and evidence.
- Codex implements explicitly scoped repository changes and runs available tests.
- Muse performs only tasks explicitly authorized by Luca and records evidence.

## Safety boundaries
- Work on feature branches; never commit directly to `main`.
- No production deployment, betting activity, bookmaker access, or production-system modification through this bridge.
- Never commit databases, backups, credentials, tokens, cookies, personal data, bookmaker data, or other secrets.
- The repository is public: all content must be sanitized and suitable for public disclosure.
- No spending or paid services without explicit approval.
- Do not claim a test, permission, or operation succeeded without verifiable evidence.

## Change workflow
1. Create a dedicated branch from the current `main`.
2. Record scope, owner, acceptance criteria, risks, and rollback plan in `TASKS/`.
3. Implement the smallest safe change.
4. Record patch details in `PATCHES/` and test evidence in `TESTS/` or `EVIDENCE/`.
5. Request review; no automatic merge to `main`.
6. Luca explicitly authorizes any merge or production action.

## Evidence labels
Use: VERIFIED, PARTIAL, ASSUMPTION, UNKNOWN, FAILED. Include timestamps in ISO 8601 UTC where practical and identify the source of each claim.
