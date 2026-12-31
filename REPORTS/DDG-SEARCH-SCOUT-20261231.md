# DuckDuckGo Search Scout — skill staging 2026-12-31

Verdetto: PARTIAL / STAGING. PAPER €0. Nessun routing autonomo, nessuna probabilità/selezione calcio.

## Valutazione wrapper
- `ddgs`/`duckduckgo_search` e MCP community (`ddg-mcp`, duckduckgo-mcp-server): scraping endpoint ricerca, non ufficiali, fragili, rischio rate-limit/ToS. **Rifiutati a runtime, non installati.**
- `ddg-ai-chat`: automazione AI chat non ufficiale/fragile. **Escluso.**
- Scelta: **Instant Answer API ufficiale** `api.duckduckgo.com`, client stdlib Python, zero dipendenze, zero credenziali, costo €0.

## Skill creata
- Path staging: `skills/ddg-search-scout/` (`ddg_search_scout.py`, `SKILL.md`, `test_ddg_search_scout.py`)
- SHA256: ddg_search_scout.py `a555516e537919161f3a4776306ed291b4c3a089a4e901488a799cbbebe3cae0`, SKILL.md `bdff7755bf0d06ccda7dc3c325e15c19edf179d952083ca4368093066536ff1c`, test `50dea58970ad8daa0d18acd2c6a368221fc2289b38270964363ca5d06da2453b`
- Rate limit locale: 1 req/2s, max 100/giorno, cache 1h, HTTP 429 = stop senza retry loop.
- Policy gate: query probabilità/quote/schedine/pronostici/multigol/over/BTTS bloccate.
- Output: abstract, abstract_url (fonte), abstract_source, related, verified, paper_eur=0.

## Test
- Unitari: 5/5 PASS (fonte verificata, cache, rate limit, policy block, daily cap).
- Live: query "Python programming language" PASS, fonte Wikipedia https://en.wikipedia.org/wiki/Python_(programming_language), verified=true. Una query entità debole ha restituito vuoto (limite noto Instant Answer, non ricerca web completa); una connessione chiusa remota gestita come ScoutError senza retry loop.

## Limiti / prossimo passo
- Instant Answer copre entità/definizioni; non sostituisce Perplexity/browser.search per ricerca completa.
- Promozione fuori staging solo con decisione Luca; rollback = rimuovere cartella skill.
