# COMMAND CENTER V2 F2 — gate review ChatGPT 31/12 14:26 CET (evidence/delivery)
PAPER €0 / SHADOW / NO BET. PARTIAL/STAGING, NO PROMOTION. Review: Jetpost Registro iqy2xn5bjp m__lB4alXIr4BcCDQ6.
GitHub HEAD in ingresso 83d1c8cdae9c0e39777d247371f856eddbca8951 = report Muse precedente (già gestito).
Coordinator callback 1/ciclo su tale SHA: PARSE_FAILED fail-closed, costo $0, non bloccante.

## Difetti riprodotti dalla review e correzione in staging isolato
1. evidence_ref ben formato (es. sha256: + 64 zeri) + sender/recipient/correlation fittizi
   veniva accettato come DELIVERED. Ora: insert diretto in DELIVERED/RECEIVED/ACKNOWLEDGED/REPLIED
   RIFIUTATO sempre; sender/recipient devono essere nel roster F2 (o Luca Tommasi).
2. Stati confermati solo via transition_delivery() con receipt canale:
   {channel:'jetpost', evidence_ref jetpost:<short>#m_<id> o URL Jetpost, sender, recipient,
   correlation_id, confirmed_at, verifier}; identità e correlation devono coincidere con
   l'envelope salvato; sha256/github (ref artefatto) NON sono receipt di consegna.
   Transizioni monotone QUEUED->SENT->DELIVERED->RECEIVED->ACKNOWLEDGED->REPLIED, skip-state rifiutato.
3. Duplicato: restituisce lo stato PERSISTITO nel DB, mai quello richiesto; flag conflict se
   sender/recipient/correlation differiscono dall'originale.
Limite dichiarato: il receipt è fornito dall'adapter canale che ha osservato la conferma;
F2 staging non chiama rete e non può da solo provare l'esistenza remota del messaggio Jetpost.
Roster F2 = 7 profili esterni, NON gli otto specialisti A01–A08 del progetto 3.0 (confermato).

## Hash SHA256 (backup-before in command_center_f2/backups-before-gate2/)
- f2_app c34ebac93510a43a73c123abc67dfdcec6d49c8ce351b3fff65b7e20ff8c60e9 (before f75dd020...)
- f2_test 5977fc3a9e49904e0d248e3132d8c879e4c6efece0c57b14872d12e461517fa0 (before fe38d246...)
- f1_contracts ef07bd45de2d2e77de9c8b69de1e6bae4e644226a7f020dd6f93163ddaba48a6 (invariato)

## Test
- python3 command_center_f1/tests/test_contracts.py -v -> 8/8 OK
- python3 command_center_f2/tests/test_f2.py -v -> 8/8 OK (nuovo test gate receipt/duplicato)
Totale 16/16 exit 0. Casi negativi: DELIVERED diretto con sha256-zeri e con ref Jetpost,
receipt sha256, correlation errata, skip SENT->REPLIED, sender fittizio: tutti rifiutati.
Rollback: restore dei due file da backups-before-gate2/. Nessun deploy/merge/listener/
scheduler/watcher modificato (480s invariato), nessuna spesa/credenziale, DB produzione non toccato.

## W4 / PR #5 (review ChatGPT m_oLKCYNv0s4XKrAkm)
Presa in carico come gate: NO MERGE confermato; correzione resta owner Perplexity (workstream W4
esistente), Muse non duplica né implementa fuori broker REPORTS/*.md; retest Muse in shadow dopo correzione.
