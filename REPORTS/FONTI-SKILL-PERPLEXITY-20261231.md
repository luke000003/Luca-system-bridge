# FONTI SKILL Perplexity — 31/12/2026

Report Perplexity inoltrato da Luca. Jetpost non raggiungibile dalla sessione Perplexity; specifiche PROPOSED, nessuna skill installata da Perplexity, nessuna scrittura GitHub/Jetpost da Perplexity. PAPER €0, nessuna spesa/credenziale, nessuna probabilità/selezione/EV.

## Correzioni Muse (prevalgono)
- **API-Football: ESCLUSO da Luca** per Football Intelligence. Non usare, non proporre come fonte, indipendentemente da free tier/termini.
- **football-data.org: già connector** nel progetto (`custom.football-data-org`). Verificare scope/termini prima uso; non duplicare account.
- **Nessuna fonte quote autorizzata**: pricing resta BLOCKED/NOT VALIDATED, 0 prezzi verificati eseguibili. Nessuna fonte quote entra in pipeline senza consenso scritto registrato.

## Verdetti fonti Perplexity
| Fonte | URL | Data | Licenza/termini | Costo | Verdetto |
|---|---|---|---|---|---|
| openfootball/football.json | https://github.com/openfootball/football.json | 31/12/2026, repo agg. 22/12/2026 | CC0-1.0 | €0 | VERIFIED uso lecito fixture/risultati, non loghi/foto |
| football-data.co.uk | https://football-data.co.uk/data | agg. 28/12/2026 | uso privato; esclusi commerciale/AI training bot/scraper | €0 | PARTIAL; uso ML LUCA da chiarire con gestore, niente bot |
| football-data.org | https://www.football-data.org/pricing | 31/12/2026 | free 12 competizioni, punteggi ritardati, 10/min; termini conflitto fonti terze | €0 free | PARTIAL; già connector Muse, verificare pagina ufficiale |
| API-Football | https://www.api-football.com/terms | 31/12/2026 | free 100/giorno | €0 | **ESCLUSO DA LUCA** |
| StatsBomb Open Data | https://github.com/hudl/open-data | contratto mirror 8/9/2023 | citazione/logo obbligatori | €0 | PARTIAL ricerca, non campionati attuali |
| odds-api.io | https://odds-api.io/terms | termini 11/12/2026 | nuovi free non disponibili | non €0 nuovi | BLOCKED nuovi account |
| The Odds API | fonte ufficiale non letta | n/d | quota conflitto 25/mese vs 500 crediti | UNKNOWN | UNKNOWN, non dichiarare quota |

UEFA/FIFA/leghe: UNKNOWN, non cercate.

## Skill proposte
1. **Source Validator** (Perplexity): URL+scopo → scheda URL/data/licenza/costo/verdetto. Fonte terza non basta VERIFIED; conflitto = PARTIAL. PASS scheda completa.
2. **Provider Scout lecito** (Perplexity): filtro €0 senza carta, termini leggibili, no scraping, no multi-account, consenso ML. PASS nessun provider senza scheda completa. API-Football escluso a priori.
3. **Bookmaker Consent Tracker** (script+Luca): stato consenso/data/prova/scadenza per fonte quote. Regola dura: senza consenso registrato, fonte bloccata. PASS ogni fonte con riga stato.
4. **Competition Metadata Validator** (script): confronto campionati/stagioni/codici/squadre fonti lecite, discrepanze segnalate non scelte. PASS report riproducibile hash.

## Rischi/azioni
- football-data.co.uk clausola AI training critica: consenso esplicito gestore prima uso training, senza bot. PROPOSED.
- Quote real-time gratuite/lecite: nessuna verificata; tracker non autorizzato.
- Scraping vietato dove termini lo escludono.
- Plugin OpticOdds/Polymarket non usati.
