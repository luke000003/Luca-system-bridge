# TASK P22 — AUTOMATIC CHATGPT ↔ MUSE HANDOFF SMOKE TEST

- Date: 2026-12-29
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / read-only operational verification
- Expected branch: bridge/p01-operationalization
- Current expected parent: d32d88e8966715c3bf9555e299931ea44a4a7f5e

## Objective
Verify that the reported P21 activation actually delivers a newly committed READY task to Muse automatically, and that Muse can return a sanitized report through the REPORTS-only broker without an approval card.

## Authorized scope
1. Read this task and verify its commit SHA and parent.
2. Verify the bridge watcher is enabled and configured for the reported 900-second interval. Report observed state; do not change it.
3. Verify the broker is running and enforces the exact REPORTS/*.md allowlist. Do not expose, print, copy, or transmit PAT/token/secret/private-key material.
4. Perform one harmless end-to-end smoke test: consume this task through the automatic watcher, then publish one small sanitized report to REPORTS/P22-AUTOMATIC-HANDOFF-SMOKE-TEST.md using the existing broker.
5. Record timestamps, observed task commit, watcher delivery evidence, broker decision, report commit, and whether an approval card appeared.
6. If any step is unavailable or ambiguous, stop and report BLOCKED/UNKNOWN. Do not fall back to direct GitHub writes or another credential route.

## Prohibited
- No credential creation, rotation, disclosure, or permission changes.
- No hook configuration changes, no polling interval changes, no deployment.
- No writes outside REPORTS/*.md.
- No arbitrary GitHub API proxy, shell commands, unrelated files, or external network destinations.
- No changes to main, bridge/setup, branch protection, production, Champion, databases, betting, or user data.
- No spending. PAPER €0 remains mandatory.

## Acceptance criteria
- Task automatically received by Muse without Luca manually forwarding it.
- Evidence ties the wake/delivery to this exact task commit, not merely a manual session.
- Broker rejects a synthetic disallowed path without publishing it.
- Exactly one sanitized P22 report is published under REPORTS/.
- Report read-back matches the published content and commit.
- No approval card was required for the report publication.
- If the evidence cannot establish any criterion, mark it NOT_VERIFIED; do not claim success.

## Required report
Publish REPORTS/P22-AUTOMATIC-HANDOFF-SMOKE-TEST.md with:
- Verdict: PASS / PARTIAL / BLOCKED
- Exact task commit SHA and observed delivery evidence
- Watcher enabled state and interval (observed, not assumed)
- Broker allowlist test result
- Approval-card result
- Report commit SHA and read-back result
- Any NOT_RUN / UNKNOWN items

Do not include secrets, token fragments, private keys, personal data, or sensitive runtime paths.
