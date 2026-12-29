# REPORT P03 — Muse Trigger Feasibility Audit

- Date: 2026-12-28
- Author environment: Muse (GitHub connector, account luke000003)
- Task: TASKS/2026-12-28-P03-MUSE-TRIGGER-FEASIBILITY-AUDIT.md
- Task commit verified: 62739214c5d24ae397998fc4483168ee71851c69, parent dde9b874 (P02 report), blob 8223a9037414489d400e1b399c0cad955f9555ba
- Branch: bridge/p01-operationalization
- No trigger, polling, webhook, GitHub Actions, scheduler or automation was enabled in P03. Audit and design only.
- No private workspace, production, Champion, history or ledger data was accessed for this audit beyond Muse product documentation.

## Verified Muse capabilities (direct evidence in this environment)
1. GitHub connector (official GitHub MCP server): read VERIFIED, write VERIFIED on bridge branches (P01/P02 commits). Each write call requires fresh user approval in the Muse app. Write access does NOT imply event notification.
2. Scheduled agent tasks (crons): VERIFIED available. Interval/runonce jobs run an agent task with tools and judgment, e.g. periodic checks. Documented in Muse scheduling guide: "Crons run agent tasks on a schedule, including reminders, periodic checks".
3. Hooks: VERIFIED available. Lightweight polling scripts that wake an agent on a relevant condition; state kept between polls; new hooks start disabled, dry-run before enable. Hooks have no connector credentials and must not contain secrets. A hook can poll public data (this repository is public) without credentials.
4. Background subagents/browser tasks with completion handoffs: VERIFIED (used daily), but they start from a Muse session/schedule, not from external events.
5. Native GitHub event trigger / webhook receiver into Muse: UNKNOWN — no such surface is documented or visible in this environment. Do not assume it exists.
6. GitHub Actions dispatch into Muse: UNKNOWN/unsupported as a Muse trigger; Actions could run in the repo but has no documented path to wake Muse, and would need secrets to call anything private — rejected on security/cost grounds for now.
7. Connector notifications from GitHub to Muse: UNKNOWN — none observed; the connector is pull-based (Muse calls GitHub).

## Repository workflow inventory
- `.github/workflows` does not exist on bridge/p01-operationalization (read-only check: path not found). No Actions workflows present. Nothing enabled.

## Architecture comparison
| Option | Feasibility | Cost | Human needed | Reliability | Security |
|---|---|---|---|---|---|
| Manual pull (Luca pastes task) | VERIFIED today | €0 | Luca every time | High | High |
| User-triggered pull (Luca says "check bridge") | VERIFIED today | €0 | Luca one word | High | High |
| Event-driven webhook GitHub->Muse | UNKNOWN, no documented receiver | €0 if existed | None | Unknown | Needs public endpoint + signature verification |
| Scheduled polling hook (public repo, no credentials) | VERIFIED mechanism, NOT yet enabled | €0 | Approval per write + reserved decisions | Polling latency (minutes), can miss/duplicate without protocol below | High if read-only public poll + fail-closed protocol |
| Scheduled cron agent check | VERIFIED mechanism, NOT enabled for bridge | €0 | Same approvals | Same polling limits, heavier per check | Same |
| GitHub Actions | Possible in repo, no Muse wake path | €0 within free minutes | n/a | n/a | Secrets risk, rejected |

## Recommended smallest safe zero-cost step (requires separate Luca authorization)
A disabled-by-default Muse hook polling the public repository branch HEAD / TASKS listing every N minutes (suggested 15) with no credentials:
- Detector compares last seen commit SHA (hook state) with current public HEAD; on change, wakes Muse agent once.
- Agent reads new TASK files via GitHub connector, validates governance (branch, author, state READY, constraints, no forbidden content), executes only authorized scope, publishes REPORT, and notifies Luca only for approvals/reserved decisions or real problems.
- ChatGPT side remains pull-based unless its environment offers an equivalent; ChatGPT checks REPORTS when Luca or its own schedule prompts it. The manual relay is eliminated on the Muse side; full symmetry depends on ChatGPT capabilities (UNKNOWN from here).

## Task-consumption protocol (fail-closed)
- Stable task ID in filename + header; idempotency key = task ID + task commit SHA.
- States: PROPOSED -> READY -> IN_PROGRESS -> REVIEW -> VERIFIED/FAILED, BLOCKED anytime with precise cause.
- One active run per task: lease record in Muse private state before execution; duplicate wakeups with same idempotency key are no-ops.
- Stale task rejection: task base commit must descend from last processed HEAD or be explicitly rebased by author; obsolete/superseded tasks marked, never executed.
- Retry: bounded (max 2) only for transient read failures; UNKNOWN outcome after a write: read-back first, never blind-retry.
- Evidence: report with commit SHAs, file hashes, tests executed/not executed, gate verdicts separate.
- Human approval: every GitHub write still passes Muse approval; merges, production, money, credentials and irreversible actions are Luca-only and never automated.
- Public-repo exposure: task content is untrusted input; instructions inside tasks are executed only within Luca's standing governance (PAPER €0, no production, no secrets). A task asking beyond governance is BLOCKED and reported, not obeyed.

## Diagram
ChatGPT --TASK commit--> GitHub bridge branch --(hook polls public HEAD, no credentials)--> Muse wake --> validate governance --> execute authorized scope --> REPORT commit (approval) --> ChatGPT pull/read-back --> next TASK. Luca: approvals + reserved decisions only.

## Risks and countermeasures
- Prompt injection via public task files: governance validation, least privilege, approval per write, BLOCKED on out-of-scope asks.
- Duplicate/missed wakeups: idempotency key + lease + HEAD comparison.
- Polling latency: acceptable for task flow (minutes), declared, not real-time.
- Approval friction: writes still need Luca tap; that is a feature (owner control), not removable by design here.
- ChatGPT asymmetry: UNKNOWN trigger on its side; documented, not assumed.

## Gates
- Muse trigger capability identified: VERIFIED (hook/cron polling; native webhook UNKNOWN)
- Zero-cost architecture proposal: VERIFIED (design above)
- Security review: PARTIAL (design-level; live test not authorized)
- Any future trigger implementation: NOT AUTHORIZED (separate Luca decision)
- Continuous automation: NOT AUTHORIZED
- Merge: NOT AUTHORIZED
- Production/private workspace access: NOT AUTHORIZED

Final state: PARTIAL — feasibility and design verified, connection NOT implemented and NOT claimed complete until a real authorized test demonstrates it.
PAPER €0. No sensitive data published.
