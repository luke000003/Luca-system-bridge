# Security

This repository is PUBLIC. Assume everything committed is world-readable forever.

## Forbidden content
Databases, backups, ledger, historical data, credentials, tokens, cookies, sessions, personal data, bookmaker account information, sensitive logs, private keys, `.env` files.

## Preventive controls (fail-closed)
- `.gitignore` blocks database/backup/credential patterns.
- Before any push, the executor scans the exact file set for forbidden extensions, secret-shaped strings and personal-data patterns; any hit blocks the push.
- Evidence is hashes and sanitized manifests only (see `EVIDENCE/EVIDENCE_POLICY.md`).
- No credential is ever pasted in chat, tasks, reports or commits; secure vaults only.

These controls reduce risk; they do not guarantee absolute detection. When in doubt, do not publish.
