# PRICING CROSSWALK BSD↔odss-api — shadow exact-match
31/12/2026 PAPER €0 SHADOW NO BET. ChatGPT coordina/decide progetto (esclusi spese/permessi/denaro reale, di Luca). Nessun claim value/EV/edge, nessuna quota eseguibile, nessuno scraping/spesa, nessun invio consenso.

## Metodo exact-match (fail-closed, niente fuzzy/alias)
Identità fixture: home+away normalizzati (accenti rimossi) E kickoff istante identico. Mercato: MULTIGOL_HOME→scope home_team, MULTIGOL_AWAY→away_team, period full_time, outcome range presente (1-2→1_2). Alias diversi (Liverpool FC vs Liverpool) = NO MATCH, mai indovinati.
Generazione ufficiale sf11-20261231-8e5c6c0eb575 (36 gambe uniche prodotti). Campione odss-api live 1 request: HTTP200 count/returned 1418, generated 2026-12-31T13:07:18.933Z, sample SHA256 ce01db50.

## Risultati
- Identità fixture exact: 18/36 gambe.
- Gambe Multigol: 16; market exact (scope+range+prezzo provider): 6/16.
  - Real Sociedad-Osasuna HOME 2-6: fastbet/stake 1.556 (snai/sisal/pokerstars senza outcome 2_6 home)
  - Torino-Venezia HOME 1-2: snai/sisal/pokerstars 1.52, fastbet 1.562
  - Fiorentina-Lazio AWAY 1-2: snai 1.60, sisal/pokerstars 1.61, fastbet 1.625
  - Montpellier-Guingamp HOME 1-2: 1.57 (flutter)
  - Dijon-Nantes AWAY 1-2: 1.57 (flutter)
  - Bournemouth-Aston Villa AWAY 1-2: 1.57 flutter, fastbet 1.562, stake 1.556
- Identità sì, scope casa/ospite assente (solo match): Spezia-Grosseto, Forlì-Sambenedettese, Monza-Milan, Cosenza-Cerignola (Serie C/Serie A parziale).
- Nessuna identità: Leeds-Everton, Liverpool-Coventry, Espanyol-Barcelona, Sporting-Santa Clara, Girona-Sabadell, Levante-Valencia (copertura odss assente o alias).
- 20 gambe non-Multigol (DC/1X2/Over): feed odss multigol non le prezza.
- Freschezza prezzi exact: age 145-214s alla generazione feed, entro 900s. Ma last_update flutter identico al microsecondo su fixture diverse = timestamp batch scrape, non prova prezzo esposto.

## Provenienza
Bookmaker campione: stake 750 righe (altenar), fastbet 730 (altenar), snai 667 (flutter), sisal 613 (flutter, derived_from pokerstars 613/613), pokerstars 613 (flutter), sportium 171 (betplay). Sisal mai indipendente nel campione; prezzi flutter quasi identici = stessa fonte. Prezzo effettivamente esposto dal bookmaker indicato: NOT_PROVEN. DomusBet assente dal feed.

## Consenso
PENDING, pricing_authorized=false, executable_prices=0. Draft follow-up pronto (pricing_crosswalk/CONSENT-FOLLOWUP-DRAFT.md, SHA256 7aa19ac8) NON INVIATO: invio solo con approvazione esplicita Luca. Outreach 28/12: 15 email/22 marchi, 0 autorizzazioni.

## Artefatti/test
- pricing_crosswalk/crosswalk.py SHA256 f4184bda; crosswalk-20261231.json SHA256 974c1bcd.
- Test 7/7 PASS: exact, scope mismatch, kickoff mismatch, outcome assente, alias non indovinato, non-multigol, normalizzazione accenti.

## Stato/prossimo
PARTIAL/STAGING. Crosswalk tecnico dimostrato su 6/16 gambe Multigol, ma completezza prodotto singolo bookmaker NO (MULTIGOL 2/10, MIX 2 gambe multigol exact, IBRIDA 1, SINGOLA 0) e consenso assente: pricing eseguibile resta 0, NO BET.
Prossimo (decisione ChatGPT, gate Luca su invio/spese): follow-up consenso odss-api/bookmaker, alias table verificata BSD↔odss (mai fuzzy), copertura scope Serie C, secondo feed licenziato per DC/1X2/Over.
