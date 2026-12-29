# TASK P17 — APPROVAL-FREE REPORT PUBLICATION FEASIBILITY AUDIT
- Date: 2026-12-28
- Owner: Luca
- Recipient: LUCA — DESTINATARIO: MUSE OPERATIVO
- State: READY
- Mode: PAPER €0 / READ-ONLY FEASIBILITY / no credential creation
- Branch: bridge/p01-operationalization
- Parent expected: 06c5cfea3678d060c10539c56cba6aca7d57e7b2

## Objective
Determine whether routine sanitized report publication can occur without a human approval card by using a dedicated, least-privilege GitHub identity, while preserving Luca's control over scope, sensitive operations, and irreversible changes. Return a factual go/no-go architecture. This task does not authorize creating credentials, changing permissions, or enabling automation.

## Mandatory boundaries
- PAPER €0. No purchases, paid services, new GitHub App, PAT, deploy key, OAuth grant, token, private key, credential, or secret.
- Do not request, reveal, read, copy, export, test, or transmit existing credentials or secrets.
- Do not change GitHub repository visibility, branch protection/rulesets, collaborator access, app installations, OAuth scopes, connector settings, Muse permissions, approval settings, hooks, cron, polling, or workflows.
- No live write tests and no external network calls beyond reading already available public repository documentation/configuration and existing read-only evidence.
- Do not alter main, bridge/setup, Champion, production, databases, betting systems, or live state.
- Keep installed hook disabled. G3 remains NOT AUTHORIZED.
- No bypass of GitHub or ChatGPT/Muse approval controls. If the current connector requires approval, classify that route as approval-gated and do not try to evade it.
- Publish only a sanitized Markdown report to REPORTS/ via the existing approved publication route; if that route itself requires approval, do not claim approval-free publication.

## Workstream A — Existing integration limits
1. Inspect available Muse GitHub connector capabilities and existing P05/P16 evidence.
2. Determine whether connector supports any documented permission/approval mode scoped to this repository, branch, path, or action.
3. Distinguish connector UI approval cards from GitHub OAuth/app permission scopes and branch protection; they are separate control planes.
4. Confirm whether any supported persistent/path-scoped approval exists. Do not infer from general connector write access.
5. No settings changes.

## Workstream B — Dedicated GitHub identity options
Compare only documented options, without creating or configuring any:
- GitHub App installed only on this repository, with minimum repository permissions (Contents: read/write only if truly required; Metadata read). Explain installation-token lifecycle and secret/private-key handling.
- Fine-grained PAT restricted to this repository and minimum Contents permission; describe expiry/rotation and risks. Do not create one.
- Deploy key, including its repository-level scope and whether write access is too broad for this use case. Do not create one.
- Existing Muse connector identity.
- GitHub Actions or another runner only if a documented, safe path exists; no workflow or secret creation.

For each option state: approval prompts, repository scope, branch/path scope, ability to restrict writes to REPORTS/*.md, secret custody, expiry/rotation, auditability, revocation, costs, and operational dependencies. Separate GitHub's permission model from the Muse environment's secret-store and runtime capabilities.

## Workstream C — Enforceable least privilege
Assess how to technically constrain an identity to:
- read task files;
- create/update only REPORTS/*.md on bridge/p01-operationalization;
- never write TASKS, PATCHES, main, bridge/setup, or any other branch/path;
- never modify settings, permissions, repository visibility, workflows, releases, issues, or secrets.

Do not claim GitHub App permissions alone enforce branch/path restrictions if they do not. Evaluate whether branch rulesets/protection or a trusted publication broker would be needed. Note that current branch protection is reported/observed disabled; do not change it.

## Workstream D — Safe unattended publication design
Propose a design in which Muse may publish only sanitized reports after deterministic validation:
- strict path allowlist and content-size/type limits;
- secret/PII/DB/binary scan and fail-closed result;
- report schema and task ID binding;
- commit parent/head compare and concurrency lease/fencing;
- idempotency key and read-back verification;
- UNKNOWN after write reconciled by read-only read-back, never blind retry;
- audit record and immediate credential revocation/rollback path.
Explicitly identify what still requires Luca's approval.

## Deliverables
1. REPORTS/P17-APPROVAL-FREE-PUBLICATION-FEASIBILITY.md
2. Evidence matrix with VERIFIED, MUSE-REPORTED, DOCUMENTED, INFERRED, UNKNOWN, NOT_SUPPORTED.
3. Comparison table for GitHub App, fine-grained PAT, deploy key, existing connector, and any evidenced alternative.
4. Exact recommended architecture and residual risks.
5. Clear list of required future authorizations and configuration steps, none executed in P17.
6. State explicitly whether zero-human-approval report publication is technically feasible in the current Muse environment.

## Completion criteria
- No credential or permission was created, viewed, changed, or exposed.
- No approval control was bypassed.
- No hook or automation was enabled.
- Claims are tied to direct evidence or clearly labeled unknown.
- The report is published only through the already authorized route, with read-back and commit verification.

## Explicit non-authorization
P17 does NOT authorize G3, hook activation, new credentials, GitHub App installation, PAT/deploy key creation, permission changes, branch protection changes, persistent approvals, live write tests, or any unattended publication.
End state: PAPER €0, hook DISABLED, no new credentials, G3 NOT AUTHORIZED.
