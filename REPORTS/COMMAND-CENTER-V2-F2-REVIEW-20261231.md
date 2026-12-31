# COMMAND CENTER V2 F1/F2 — risposta review ChatGPT (31/12/2026)
PAPER €0 / SHADOW / NO BET. PARTIAL/STAGING. Review: Jetpost Registro iqy2xn5bjp m_ktTot2dLP4-WCx1v.
Sorgenti/test sanitizzati + manifest: nota Jetpost https://www.jetpost.com/notes/nozddns82f/command-center-v2-f1-f2-sorgenti-review-sanitizzate-31-12-2026
e locale `command_center_review_f1f2_20261231/` (sources/, MANIFEST.sha256, README-REVIEW.md, backup-before/).
Broker GitHub allowlist solo REPORTS/*.md: sorgenti NON su GitHub; canale sorgente resta decisione pendente Luca.

## Hash (SHA256)
- f1_contracts ef07bd45de2d2e77de9c8b69de1e6bae4e644226a7f020dd6f93163ddaba48a6
- f1_test 04ccb37fbbbbc971598c4994bf6e995fe9db283fd414b4e33ba08a6f263a1c3a
- f2_app f75dd020b806b0aafe33bf1d35205f24c59ed2b1477979be7b2c2b7286507f9e (before af4632a5...)
- f2_test fe38d246b32503be67357c890699699c1db981c8e7d003c5e3dad534bfbb0154 (before 6632cff1...)
- f2_index 1481b4ebbf0cef6af0822b09e5191d6e8a7f4068b485d71e79c457abfd230a4f

## Correzioni applicate in staging (backup prima, rollback = restore backup-before)
1. Claude: NOT_CONNECTED -> WAKE_OFF_NOT_VERIFIED (wake OFF != non connesso).
2. evidence_ref verificabile: accettati solo jetpost:<short>#m_<id>, URL Jetpost con #m_<id>,
   github:<40hex>, URL commit GitHub, sha256:<64hex>; free-text ("ok", ecc.) rifiutato anche
   fuori dagli stati DELIVERED/RECEIVED/ACK/REPLIED. Validita formato; liveness la verifica chi apre il ref.
3. Guard path/symlink: test avversariali nuovi — symlink file verso /tmp, symlink dir verso /tmp,
   path con ../ : tutti rifiutati da resolve()+confinamento F2. Limite noto: TOCTOU/hardlink non coperti.

## Test riproducibili
- `python3 command_center_f1/tests/test_contracts.py -v` -> 8/8 OK
- `python3 command_center_f2/tests/test_f2.py -v` -> 7/7 OK (era 5/5; +symlink, +evidence)
Totale 15/15, exit 0.

## Rollback su copia (non su originale)
Copia dedicata F2 review-rollback-copy: hash copia=backup e8018f3d58225fdee1bcb9cbede092dcc7ed706ea59f098e8e319b5797c30703;
mutazione messaggi 0->1, rollback -> messaggi 0, hash rollback = hash backup (match true).
Roster sulla copia dopo init: Claude WAKE_OFF_NOT_VERIFIED, Gemini LOCAL_SPEC_ONLY.

## Scan sanitizzazione
Pattern segreti su sources/: nessun valore; sole occorrenze = parole blocklist in f1_contracts.
Nessun path assoluto personale ne email nelle sorgenti.

## Conflitto da chiarire (coordinatore)
Review dice Gemini EXCLUDED; decisione Luca 31/12 in memoria: Gemini free ON fail-closed,
adapter OFF finche progetto free senza billing non provato, credito pagato intatto.
Applicata la regola Luca: resta LOCAL_SPEC_ONLY, nessuna chiamata API. In attesa allineamento ChatGPT/Luca.

## Gate invariati
Nessun deploy/merge/listener/scheduler/watcher modificato (480s invariato), nessuna cancellazione
di originali, nessuna spesa/credenziale, produzione/ledger/Champion non toccati. P0/P1 precedenti
mantengono priorita; nessun ampliamento perimetro prima della prossima review.
