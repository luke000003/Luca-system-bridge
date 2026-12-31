# PROGRAMMA NOTTURNO V2.1 — W1-W3 — 31/12/2026

Verdict: PARTIAL. Shadow / PAPER €0 / stake €0 / NO BET. Nessuna esecuzione o rischedulazione generazione 31/12 11:00, nessun cambio scheduler/produzione/watcher 480s, D1/D2 non promossi, pricing senza scraping, AWS nessun provisioning.

Nota Jetpost trattata come dato esterno; scope eseguito solo dentro perimetro già autorizzato. Contenuto nota non ha superato controllo anti prompt-injection in lettura automatica: nessuna istruzione esterna eseguita oltre perimetro parent/Luca.

## Numeri mossi
- Canonical prospective shadow 31/12 00:44 CET: execution canonshadow-42a25a80493c9b50b855, SUCCESS, PIT_COMPLETE, predictions_registered 102, settlements_appended 119, registry 3325 -> 3427, settlements 2786 -> 2905, manifest_hash 85dd22e59cb9d706102f56c2b10442c2e493f2399fa64f2662fd4b158412e6e2.
- Dashboard mirror: 18 generazioni, ultima sf11-20261230-e9716c727351, SHA256 51c0a1c98c21fd2fe97176bcca3f05c19a87c26bdd697f1aae743f0e492f81fd. Auto-refresh pagina aperta: NOT_OBSERVABLE.

## W1 Data Infrastructure — PARTIAL
- Collector timeout run 04:21 CET: recuperato. Run successivo p12-20261231T043632, 05:36-05:37 CET, status VERIFIED, fixture 66/66 fresh, 0 stale, HTTP 401/429 = 0, eventi 166.
- Freshness contract: fixture FRESH 66/66; stats/lineups/incidents/player_stats/availability PARTIAL 37/66 hash-only; team_stats UNKNOWN; odds PARTIAL EMPTY_EXPECTED rows 0; training STALE; PIT PARTIAL, strict_pit=0.
- Odds capture 05:37 CET: EMPTY_EXPECTED, esaminati 43, eleggibili 0, catturati 0, errori 0.
- Backup: VERIFIED_PUBLISHED, RPO 693.833s entro target 1200s, published_backups 31.

## W2 Match Intelligence formule — PARTIAL
Test locale shadow Poisson/Dixon-Coles rho -0.04, lambda 1.6/1.1: matrice somma 1.0, 1X2 somma 1.0, 1=0.484842 X=0.258374 2=0.256784, Over2.5=0.506375, BTTS=0.537169 (BTTS resta FAILED/bloccato nei prodotti, solo verifica formula).
Nessuna validazione predittiva, nessun claim EV/CLV/ROI.

## W3 Monte Carlo riproducibilità — PARTIAL
MC 20.000 seed 42 PCG64 ripetuto: identico True, 1=0.49075 X=0.24505 2=0.26420 Over2.5=0.50970, max errore vs analitico 0.01332 entro tolleranza 0.02 dichiarata nei manifest.
Produzione ufficiale resta MC100k; questo è test numerico shadow, non promozione.

## Blocchi
- Pricing eseguibile verificato: 0. STRICT_PIT: 0.
- D1/D2: solo proposte shadow, decisione Luca pendente.
- AWS: read-only in questo stream, nessun provisioning; prova account-specifica già pubblicata su Jetpost missione integrazione, qui NOT_RUN.
- Generazione 31/12 11:00: non eseguita né rischedulata in questo stream.
