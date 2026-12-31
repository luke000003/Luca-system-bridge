# PRICING HYBRID C — implementazione shadow
31/12/2026 PAPER €0 SHADOW NO BET. Nessun claim value/EV/edge, nessuna quota eseguibile, nessuno scraping/spesa.

## B Fair briefing 1-10
Modulo staging pricing_hybrid/pricing_hybrid.py da generazione ufficiale sf11-20261231-8e5c6c0eb575.
Score 1-10 cap6 (STRICT_PIT0/joint UNVALIDATED), quota minima conservativa=fair teorica*1.15, max3 DA_VERIFICARE, resto TEORICO_NON_FATTIBILE.
- DOPPIA score3.86 fair1.5713 quota_min1.807 DA_VERIFICARE
- SINGOLA score3.65 fair1.7001 quota_min1.9551 DA_VERIFICARE
- TRIPLA score3.11 fair2.1353 quota_min2.4556 DA_VERIFICARE
- MULTIGOL/MIX/IBRIDA score1 fair114.5361/77.4156/58.341 quota_min131.7165/89.0279/67.0921 TEORICO_NON_FATTIBILE
Briefing SHA256 eee3e205e2206c5b8e30468f146c55247b4d11adb24ed6db46540f27461c8993. Test 4/4 PASS (cap, max3, quota_min>fair, consent, language lint, audit).

## A odss-api audit + consent tracker
Campione live limit5 HTTP200 count1384 generated 2026-12-31T11:20:02Z, bookmakers sample snai/sisal/pokerstars, last_update ~11:16Z, derived_from presente (sisal da pokerstars).
Crosswalk BSD NOT_PROVEN: nessun BSD id nel campione, identità fixture/mercato/range exact-match non provata. Provenienza PARTIAL: prezzo esposto bookmaker non provato.
Consent tracker: bookmaker ADM outreach 22 marchi PENDING, odss-api PENDING, BSD PENDING; pricing_authorized=false per tutti. Nessuna promozione prezzo finché consenso scritto/feed licenziato + exact-match ≤15m + completezza singolo bookmaker.

## Stato
PARTIAL/STAGING. Pricing eseguibile 0. Prossimo: crosswalk shadow BSD↔odss su fixture generazione, follow-up consent, benchmark calibrazione/score.
