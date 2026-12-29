# REPORT P05 — Approval & Least-Privilege Audit

- Date: 2026-12-28
- Task commit verified: 4190e9e65e44b30046459f333020b5acf6f8173b, parent 174b62d0 (P04 report), blob 7fd27b9f77cfac9fadb81149b7febefc1926ab3a
- GOVERNANCE.md re-read. No settings, permissions or approvals were modified. No hook/polling/cron/automation activated.

## Observed approval behavior (VERIFIED)
- Every GitHub write executed in P01-P04 (create_branch, push_files) required a fresh approval card and returned userConfirmationRequired=true / approved. Approval granularity observed: per write tool call.
- GitHub connector documentation states: call-tool runs writes and every new/unknown tool, and each call asks for fresh approval. Read tools run under separate read permission without write approval.
- Muse permissions system supports durable connector overrides per connector action (Allow/Ask/Deny) for some connectors, removable in the permissions settings page; approval defaults live there too. Observed active grants include per-action overrides for Browser/Gmail/Instagram/Spotify and scheduled-task-scoped grants. No GitHub connector override was present in the inspected active permissions.
- The approval card UI itself is not visible to the agent; exact card labels/options (e.g. any "always allow" choice on the card) are UNKNOWN from the agent side.

## Persistent approval for GitHub writes
- Whether the GitHub connector's write action can be set to durable Allow in Settings: UNKNOWN — not documented in the connector doc, not present in active grants, and P05 forbids changing settings to test it.
- Limitation to REPORTS/ + PATCHES/ on bridge/p01-operationalization only: NOT SUPPORTED by any observed mechanism. Observed granularity is connector + action category (and in some cases scheduled-task scope), not repository + branch + path. No path/branch-scoped approval was found.
- Revocation (if a durable grant existed): permissions settings page lists standing permissions, each removable; agent tools are read-only and cannot revoke.

## Recommendation (safest practical, zero excess access)
1. Keep per-write approval for GitHub writes. It is one tap per report and is the least-privilege control that actually exists today.
2. Batch: publish report + any patch files in ONE push_files commit per task (already done in P01-P04), so approval count = 1 per task, not per file.
3. If Luca wants to explore durable Allow: check Settings > Connectors > GitHub / permissions page for a write-action Allow option; only adopt it if its scope is displayed and acceptable, knowing it would likely cover ALL GitHub writes (any repo/branch/path the App can reach), which exceeds REPORTS/+PATCHES/ least privilege. Not recommended without branch protection.
4. Enable GitHub branch protection on main and bridge/setup (Luca decision, settings change) before considering any broader approval: today branches are reported protected=false.

## Always human-approved, regardless
Permission/approval changes, branch-protection changes, merges, production changes, deletion/irreversible operations, credentials/secrets, money, and any write outside the bridge branch scope.

## Gates
- Per-write approval observed: VERIFIED
- Persistent GitHub write approval exists: UNKNOWN
- Path/branch-scoped persistent approval: NOT SUPPORTED (no observed mechanism)
- Settings changed in P05: none
- Automation activated: none

Final state: PARTIAL — friction reduction via batching verified; fine-grained persistent approval not supported by observed controls.
PAPER €0. Awaiting Luca's decision.
