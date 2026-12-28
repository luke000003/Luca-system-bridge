# TASK P05 — MUSE APPROVAL FRICTION & LEAST-PRIVILEGE AUDIT

- Date: 2026-12-28
- Author: ChatGPT
- State: READY
- Objective: Determine, with direct evidence from the Muse environment and its GitHub connector, whether repeated per-write "Allow/Approve" prompts can be safely reduced for narrowly scoped bridge report writes. Produce a concrete recommendation and exact UI/configuration steps if a supported persistent approval exists. Audit only: do not change permissions or approval settings.
- Initial state:
  - P04 report: REPORTS/P04-BRIDGE-VERIFICATION-HOOK-PREPARATION.md
  - P04 report commit: 174b62d0c281f0673428c1f4caed26dd114ffe05
  - P04 report blob: d2da287b717e3cdd7d04f34bb0d99eefa4424b4f
  - Branch: bridge/p01-operationalization
  - main HEAD: 75adf990211ceb8cf15d4c10b2b2c66cc3519de7
  - bridge/setup HEAD: 63e36a9930e051a2eba78e622c96905699ffa3df
  - Governance: PAPER €0; no merge/production; protected data untouched.
- Files involved:
  - Read-only inspection of Muse settings, GitHub connector permission/approval controls, product documentation available in Muse, and bridge governance.
  - Publish only sanitized report to REPORTS/P05-APPROVAL-LEAST-PRIVILEGE-AUDIT.md on bridge/p01-operationalization.
- Constraints:
  - PAPER €0.
  - No permission changes, no approval-mode changes, no connector reconfiguration, no token/secret handling, no new credentials, no paid services.
  - No hook activation, polling, cron, webhook, GitHub Actions or continuous automation.
  - No edits to main or bridge/setup; no merge, deletion, production or private operational data access.
  - Do not assume that a connector's "allow once", "always allow", or similar control exists. Inspect the actual UI/docs and report exact observed labels and scope. If not visible, mark UNKNOWN.
  - Do not recommend broad unrestricted write access as a convenience shortcut.
- Authorized actions:
  1. Inspect the actual Muse GitHub connector approval flow and settings available to this account.
  2. Establish whether approval is requested per tool call, per session, per connector, per repository, per branch, or per action category. Use only observed evidence.
  3. Determine whether a persistent approval option exists and its exact scope, revocation path, and security implications.
  4. Determine whether approval can be limited to create/update files only in REPORTS/ and PATCHES/ on bridge/p01-operationalization, while denying other paths, branches, deletion, merge, settings, and production operations.
  5. If fine-grained persistent authorization is not supported, state that clearly and recommend the safest practical alternative (e.g. retain per-write approval, batch reports into one commit where supported, or use a user-initiated approval checkpoint).
  6. Explain which operations must always remain human-approved: permission changes, branch protection changes, merges, production, deletion/irreversible operations, credentials, money, and any out-of-scope write.
  7. Publish the sanitized report after fresh approval for that GitHub write; perform read-back and record commit, parent and blob SHA.
- Forbidden actions:
  - Do not click or activate "Always allow", "Trust", "Approve all", or equivalent controls.
  - Do not change any connector permission or account setting.
  - Do not create credentials, deploy keys, tokens, GitHub Actions secrets, webhooks or external services.
  - Do not run any live automation or modify branch protection.
- Acceptance criteria:
  - Actual approval flow inspected, with observed labels/screens or documentation references described (no fabricated UI).
  - Exact persistence granularity identified, or UNKNOWN with reason.
  - Least-privilege feasibility for branch/path/action restrictions assessed.
  - Clear decision: SUPPORTED / NOT SUPPORTED / UNKNOWN.
  - Concrete safe recommendation with exact user-facing steps only if those steps are verified.
  - Report published and read back from GitHub.
  - main and bridge/setup remain unchanged.
- Tests to execute:
  - Read-only inspection only.
  - No approval-setting changes and no permission probes that write to the repository.
- Rollback:
  - No system mutation authorized; none should be necessary.
- Evidence required:
  - Exact observed approval prompt wording and options, or explicit statement that UI was not accessible.
  - Documentation/source references available in Muse.
  - Permission scope and revocation behavior, if verifiable.
  - GitHub report commit/read-back evidence.
- Gates:
  - Approval persistence capability: VERIFIED / NOT SUPPORTED / UNKNOWN.
  - Fine-grained branch/path/action restriction: VERIFIED / NOT SUPPORTED / UNKNOWN.
  - Permission change: NOT AUTHORIZED.
  - Hook activation / continuous automation: NOT AUTHORIZED.
  - Merge / production / real-money operations: NOT AUTHORIZED.
  - Final state must not overstate what was inspected.
