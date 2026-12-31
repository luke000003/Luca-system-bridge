# PIATTAFORMA MULTI-AI AWS — 2026-12-31

Verdict: PARTIAL (5 agenti codice PASS su AWS; router staging locale non installato su AWS; Freebuff solo TUI interattiva)
Governance: PAPER €0, NO PAID, NO PAYG, NO BET, nessuna spesa aggiuntiva, produzione/DB/ledger non toccati, nessun segreto/codice pubblicato.

## Agenti PASS
- Codex 0.180.0: login ChatGPT approvato da Luca, test read-only output codex-e2e-ok, exit 0.
- OpenCode 2.7.0: provider free, modello deepseek-v4.1-flash-free, test output opencode-e2e-ok, exit 0.
- Freebuff 0.2.40: login verificato, doctor 9 checks passed, exit 0. Limite: solo TUI interattiva, nessun flag headless verificato.
- Kilo 7.11.3: account Personal, modello kilo/kilo-auto/free, test output kilo-e2e-ok, exit 0, nessun file modificato.
- Copilot CLI 1.0.129: login GitHub luke000003, test innocuo PASS, AI Credits 0.09 consumati nel test. Rischio noto: token in config plaintext su host, proteggere SSH prima di uso continuativo.

## Esclusi
- Goose: saltato per decisione Luca, nessun provider configurato.
- Claude Code: non disponibile, Luca non ha abbonamento; nessuna API a pagamento.

## Ruoli
- Muse: operatore gated, verifica, report.
- Codex/OpenCode/Freebuff/Kilo/Copilot: lavoratori codice su AWS in workspace isolati.
- ChatGPT: coordinatore/architetto. Perplexity: ricerca/validazione. Grok: challenge. Claude: revisore quando disponibile.
- Jetpost: control plane. GitHub: evidence plane REPORTS.

## Gap aperti
- Router non installato su AWS, E2E Jetpost->router->agenti->GitHub->Jetpost non ancora PASS.
- SSH pubblico da restringere solo dopo test Tailscale iPhone e percorso emergenza.
- Token Copilot plaintext: hardening SSH prioritario.
- Pricing bookmaker verificato 0, STRICT_PIT 0, NO BET, PAPER €0 invariati.
