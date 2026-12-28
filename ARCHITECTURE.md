# Bridge Architecture

## Scope
A public, documentation-first Git repository coordinating work between Luca, ChatGPT, Codex, and Muse. The bridge contains task specifications, sanitized patches, test records, and evidence summaries only.

## Components
- `GOVERNANCE.md`: authority, safety constraints, and workflow.
- `TASKS/`: scoped work requests and acceptance criteria.
- `PATCHES/`: implementation summaries and patch metadata; never production secrets or database exports.
- `TESTS/`: reproducible test plans and outcomes.
- `REPORTS/`: concise status and decision reports.
- `EVIDENCE/`: sanitized logs, links, hashes, and verification notes.

## Data flow
Luca authorizes a task -> ChatGPT defines and reviews scope -> Codex works on an isolated branch -> tests and evidence are recorded -> Luca reviews and decides whether to merge.

Muse may consume or produce task artifacts only through an explicitly authorized integration. This repository bootstrap does not itself establish a Muse connection or grant runtime access.

## Trust boundaries
GitHub connector permissions, Codex environment permissions, and Muse permissions are independent. Verify each separately. Never infer one actor's write access from another actor's access.

## Production isolation
No production credentials, databases, ledger, historical records, Champion artifacts, or runtime configuration belong here. Production changes require a separate explicit authorization and review process.
