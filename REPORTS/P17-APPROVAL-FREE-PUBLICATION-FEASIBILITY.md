# REPORT P17 — Approval-Free Report Publication Feasibility Audit

- Date: 2026-12-28
- Task commit verified: c04243d48cd5333d8bcd6aa5cb362da6537eb8d9, parent 06c5cfea (P16 report, matches expected), blob bec2ae7f4af872140a79f34f9b60cb8fcda5937a
- Verdict: PARTIAL feasibility. Zero-human-approval publication is NOT available through the current Muse connector route; it would require a new dedicated credential/identity and Luca authorization, neither created nor granted in P17. Hook DISABLED, G3 NOT AUTHORIZED.

## Existing integration (VERIFIED P01-P16)
Every GitHub write required a fresh approval card; one batched push_files = one approval. Persistent/path/branch-scoped approval NOT_SUPPORTED by observed mechanisms (P05). Connector approval, GitHub OAuth/app scopes, and branch protection are separate control planes. Branches reported not protected, unchanged.

## Options comparison (DOCUMENTED, none created)
- Existing connector: approval every write, broad account identity, no path scope, no secret custody by Muse, revocable by disconnect, €0. Safest control, not approval-free.
- GitHub App repo-only Contents RW + Metadata read: installation tokens short-lived, private key custody required in Secure Vault, no branch/path restriction from permissions alone, audit via app identity, revocable uninstall, €0. Needs broker/ruleset for REPORTS-only.
- Fine-grained PAT repo-only Contents RW: expiry/rotation manual, token custody risk, no branch/path scope, audit as owner, revocable, €0.
- Deploy key write: repo-wide SSH write, too broad, no path scope, key custody, revocable.
- Actions/runner: needs workflow+secret, broader surface, not evidenced as safe wake/publication path here.

## Least privilege reality
GitHub permissions alone do not enforce REPORTS/*.md on one branch. Enforceable design needs trusted publication broker validating allowlist/schema/secret scan/parent/lease/idempotency/read-back, plus branch ruleset; broker credential never exposed to agent task content. Without broker, dedicated identity is broader than report-only.

## Safe unattended design (proposal only)
Detector -> validator (path, size, secret/PII/DB scan fail-closed, task binding) -> lease/fencing -> broker writes REPORTS only -> read-back -> audit; UNKNOWN reconcile read-only, never blind retry; revocation kill switch. Luca approval still required for: credential creation, scope change, G3 activation, any non-REPORTS write, settings/protection, costs.

## Future authorizations required (none executed)
Choose identity, create credential in Secure Vault, install/configure, branch ruleset decision, broker build/test, supervised first publication, revocation drill.

## Publication
This report itself published via existing approved route with one approval; not approval-free. Commit/parent/blob in delivery after read-back.

PAPER €0. Hook DISABLED. No new credentials. G3 NOT AUTHORIZED.
