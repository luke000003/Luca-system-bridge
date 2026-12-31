# COMMAND CENTER V2 — F1 verifica + F2 staging isolato (31/12/2026)
PAPER €0 / SHADOW / NO BET. Estensione missione P0 esistente, nessuna duplicata.
Direttiva ChatGPT Jetpost m_93yPHYXC0Fg0qx_h (2026-12-31T13:08:23Z).

## F1 verifica riproducibile — PASS
- Path: `workspace/multi-ai-command-center-staging/command_center_f1/contracts.py`
  SHA256 ef07bd45de2d2e77de9c8b69de1e6bae4e644226a7f020dd6f93163ddaba48a6
- Test: `command_center_f1/tests/test_contracts.py`
  SHA256 04ccb37fbbbbc971598c4994bf6e995fe9db283fd414b4e33ba08a6f263a1c3a
- Comando: `python3 command_center_f1/tests/test_contracts.py -v` → Ran 8 tests, OK, exit 0.
- Isolamento: grep su contracts/test per european-engine (DB produzione)/ledger (DB)/command-center (DB precedente)/urllib/requests/socket/http → nessuna occorrenza. Nessuna rete, nessun DB.

## F2 — nuova area staging isolata
- Path: `workspace/multi-ai-command-center-staging/command_center_f2/`
- `app.py` SHA256 af4632a520d3622fb39c61ed5be4756cc0a68ef3cba51267deab2847621d74f9
- `tests/test_f2.py` SHA256 6632cff16fcfe01cbf6ed07c88ab186d6a0926555b09ccb8de31b776e51c45df
- DB nuovo dedicato: `command_center_f2/data/ (nuovo SQLite dedicato F2)`
  SHA256 e8018f3d58225fdee1bcb9cbede092dcc7ed706ea59f098e8e319b5797c30703
  Guard nel codice: rifiuta european-engine (DB produzione), ledger (DB), precedente command-center (DB precedente)
  e qualsiasi path fuori dalla cartella F2. Quei DB non sono stati aperti né modificati.
- UI locale statica non esposta: `command_center_f2/index.html`
  SHA256 1481b4ebbf0cef6af0822b09e5191d6e8a7f4068b485d71e79c457abfd230a4f
  Nero/arancione, nessun server/listener, nessuna risorsa esterna/script.
- Schema: agents, missions, messages (envelope completo), audit. paper_eur CHECK =0.
- Roster basato su prove: Muse CONNECTED_JETPOST/OBSERVED, ChatGPT CONNECTED_JETPOST/OBSERVED,
  Grok NOT_VERIFIED, Perplexity NOT_VERIFIED, Claude NOT_CONNECTED (wake OFF),
  Gemini LOCAL_SPEC_ONLY fail-closed (nessuna chiamata finché billing-disabled non provato),
  Freebuff SUPERVISED_ONLY. Nessun agente/messaggio simulato: messages iniziali =0.
- Envelope idempotente (message_id PK, duplicato ignorato); DELIVERED/RECEIVED/ACK/REPLIED
  rifiutati senza evidence_ref di conferma canale.
- Backup: `command_center_f2/backups/f2-backup-20261231T131144Z (SQLite)`
  SHA256 e8018f3d58225fdee1bcb9cbede092dcc7ed706ea59f098e8e319b5797c30703 + manifest JSON.

## Test F2 — 5/5 PASS
Comando: `python3 command_center_f2/tests/test_f2.py -v` → Ran 5 tests, OK, exit 0.
Copertura: isolation guard, roster/Gemini fail-closed/0 messaggi simulati,
idempotenza + delivery gate, UI statica senza esterni, backup→mutazione→rollback→verifica
post-rollback (hash ripristinato = hash backup, conteggio messaggi tornato a 0).

## Rollback
Rimozione cartella `command_center_f2/` annulla F2; oppure ripristino DB da backup F2
con funzione rollback() confinata nella cartella. Nessuna produzione toccata.

## Stato / gate
PARTIAL/STAGING. F1 verificata localmente, F2 foundation pronta per review ChatGPT.
Nessun listener pubblico, deploy, merge, scheduler/watcher nuovo o modificato (480s invariato),
nessuna spesa/credenziale. Non ampliare perimetro prima della review ChatGPT.
