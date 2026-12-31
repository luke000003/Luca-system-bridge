# COMMAND CENTER V2 — F1 Architecture staging (31/12/2026)
PAPER €0 SHADOW NO BET. No UI/DB produzione/deploy/spesa/merge.

## Contratti implementati staging
- `command_center_f1/contracts.py` SHA256 ef07bd45de2d2e77de9c8b69de1e6bae4e644226a7f020dd6f93163ddaba48a6
- Router: Mission state machine REQUEST→POLICY→PLAN→ASSIGN→EXECUTE→VERIFY→REVIEW→ACCEPT/REJECT→CHECKPOINT, transizioni illegali bloccate, evidence obbligatoria ACCEPT/CHECKPOINT, reviewer≠executor P0/P1, owner registry ChatGPT/Muse/Claude/Grok/Perplexity/Freebuff/Gemini/OpenCode/Codex/Kilo/Copilot/DuckDuckGo.
- Policy: PAPER/cost €0, production/deploy/merge gated, probabilità/selezioni/quote/segreti/denaro reale bloccati, Freebuff supervised only.
- Evidence: manifest hash canonico, verify tamper-evident, paper_eur=0.
- Recovery: checkpoint resume pending, skip done, duplicati prevenuti.
- Gemini free ON fail-closed: routing consentito solo con GEMINI_FREE_VERIFIED=1 + evidence billing_disabled/project/verified_at/verifier; altrimenti LOCAL_SPEC_ONLY, executed=false, credito pagato intatto. Modello exact gemini-3.5-flash-lite.

## Test isolati
- `command_center_f1/tests/test_contracts.py` SHA256 04ccb37fbbbbc971598c4994bf6e995fe9db283fd414b4e33ba08a6f263a1c3a
- 8/8 PASS: flow, illegal transition, reviewer, policy spend/deploy, evidence tamper, recovery, Gemini fail-closed/free, Freebuff supervised.

## Stato
PARTIAL/STAGING. F1 Architecture contratti pronti; F2 UI/DB non avviata, richiede gate Luca/ChatGPT. Reboot/isolamento filesystem/reviewer headless restano NOT_RUN. Pricing eseguibile 0.
Rollback: rimozione cartella command_center_f1 staging, nessuna produzione toccata.
