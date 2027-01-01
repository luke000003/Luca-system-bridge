# MEGA AUDIT FASE 4 — checkpoint per DOTS/Dottore
PAPER €0/SHADOW/NO BET. Produzione intatta, generazione 02/01 11:00 protetta, nessuna promozione. Verdetto PARTIAL.

## P0 stabilità
Backup copia isolata reale: DB 5.533.917.184 B, raw pool 16.845 oggetti/1.490.382.656 B. Candidate verify ok=true con pool_path corretto 101,302s RSS 1.058,5 MiB; as-is ok=false pool_path assoluto non portabile. Restore-drill PASS 146,202s. Tamper raw same-size rilevato, exit CLI 0 con ok=false da gate. Deep verify timeout 1200s exit124 RSS ~1990 MiB: integrità profonda non provata, non nel ciclo 15m. Catena candidate stimata 551-826s/900s.
Queue v4 120 duplicati/40 task; v5 0 duplicati 40/40 DONE, drain STOP_ALL corretto, crash/kill-9 recuperati, corrupt fail-closed. Finding extend_lease sotto STOP_ALL senza tetto, permessi 0o660. Gate V4→V5 preparato non eseguito: review indipendente NOT RUN, autorizzazione Luca NOT AUTHORIZED.

## P1 predittiva
Macro-AUC 0.567766 CI95 [0.522,0.615]; ΔBrier vs B2 -0.004697 CI95 include 0. Resolution 0.017234, slope 1.1119, ECE 0.0408 vs B2 0.0219. Vantaggio concentrato 1X2/DC. Feature payload 0/952. Campione/composizione insufficienti; overfitting non dimostrato né escluso. Pipeline staging test 4/4.

## P1 OddsFree/Data
Cutover NO-GO. Dual-run ≥14gg snapshot distinte + STRICT_PIT>0 + identity VERIFIED>0 + review/autorizzazione. STRICT_PIT 0, identity VERIFIED 0, feature effettiva 0/66. Test 27/27 regressioni 16/16 22/22 9/9.

## Blocker owner
Codex repo/password, Claude wake, Gemini billing proof, Copilot token rotazione. Decisioni gate: drain/heartbeat tetto, budget backup/deep cadenza, pool_path portabile, exit code verify, retention FAILED.
