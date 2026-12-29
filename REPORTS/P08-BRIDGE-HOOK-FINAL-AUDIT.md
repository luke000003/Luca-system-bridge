# REPORT — Bridge Hook Final Read-Only Audit (G3 NOT authorized)

- Date: 2026-12-28
- Decision recorded: Luca does NOT authorize G3. Hook bridge-github-task-watch remains DISABLED. No configuration modified, no polling activated in this audit.
- Branch HEAD at audit: a7df8cb922df9ab05453d34f9f56641b9053a3bd (P07 report)

## Installed code
- Hook id bridge-github-task-watch, enabled=false, poll 900s, script sha256 d5495c09666e8b325abee9776034758d1fa86d19477e972c56734f24bad6231d, saved script matches file.
- Dry-run evidence (28/12): HEAD a7df8cb9 read correctly, silent/unrelated_commit, no wake, no live state seeded.
- No state file for this hook exists yet (dry-run does not seed): first live poll would seed and stay silent on current HEAD.

## Wake conditions (exact)
Wake only if ALL: fetch succeeds, HEAD sha present, HEAD != last_seen_sha, commit message matches *task:* or *TASK*. Otherwise silent (fetch_failed / no_sha / no_change / unrelated_commit). State updates before decision in live mode; dry-run never writes state.

## Security findings
- No credentials, no connector access, public unauthenticated GitHub API, curl --max-time 10, jq parsing, message JSON-escaped via jq -R: no injection path found in script.
- Rate limit: 4 polls/hour unauthenticated, well under public limits; fetch failure is silent fail-closed.
- Worker prompt enforces governance validation, REPORTS/PATCHES scope, one approval, UNKNOWN read-back, BLOCKED out-of-scope.

## Weaknesses (honest, fix before or at G3 if Luca wants)
1. Message-only filter: any commit containing "task:" wakes, including a report mentioning a task; wake is harmless (agent validates) but can cause false wakes. Stronger: check changed files under TASKS/ via compare API.
2. HEAD-only check: if a task commit and a report commit land between polls, only HEAD is seen and the task wake can be missed. Stronger: compare last_seen..HEAD file list.
3. State seeded before wake delivery: a crash between seed and wake loses that wake. Stronger: seed after wake acknowledgement or store pending sha.
4. No READY-state check in detector (by design: agent validates); malformed/stale tasks wake then BLOCKED/silent in agent.
None of these can cause unauthorized writes: approval + governance remain the controls.

## Gates
- Hook disabled: VERIFIED
- Dry-run correct: VERIFIED
- Code security: PARTIAL (weaknesses above, no credential/injection issue)
- G3 enable: NOT AUTHORIZED by Luca, not done
- Configuration changes in audit: none

Final state: PARTIAL — safe to keep disabled; hardening items 1-3 recommended before enabling.
PAPER €0.
