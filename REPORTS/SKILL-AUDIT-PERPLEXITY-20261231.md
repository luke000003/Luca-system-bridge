# SKILL AUDIT Perplexity — via Luca, 2026-12-31

Attribuzione: report Perplexity inoltrato da Luca in chat 2026-12-31 11:14 CET, pubblicato da Muse perché connettori Perplexity Jetpost/GitHub BLOCKED da piano gratuito (GitHub collegato luke000003 ma uso limitato da piano; Jetpost richiede Pro 17 USD/mese annuale, nessun upgrade/spesa). Perplexity dichiara: connettore non caricato in sessione, URL Jetpost/GitHub non aperti, missione/commento m_9zkpPu5ZIX_J66Ch/commit c2c8e2d2 non letti. Ambito read-only, PAPER €0, nessuna spesa/credenziale/probabilità-selezione calcio.

## 1. Skill installate/testate vs dichiarate
- Source Validator ricerca web/lettura pagine: VERIFIED uso interattivo, non headless.
- Altre 13 skill catalogo: UNKNOWN per Perplexity, non installate/testate da lei.
- Evidence Verifier/Router/Recovery/Cost-Quota: UNKNOWN per lei, dichiarate implementate 31/12, commit f31af0e non letto.
- Test 27/27 e 3/3: UNKNOWN, dichiarati non verificati da lei.
- Accesso Jetpost/GitHub sessione: BLOCKED, visibili connessi app ma non esposti.
- Perplexity nessuna skill installata nel sistema LUCA; ruolo ricerca/validazione fonti su richiesta, non background.

## 2. Mancanti autonomia 2-6 gennaio
- Verifica isolamento PROPOSED: agenti non scrivano fuori worktree; tool interni OpenCode/Codex/Kilo non limitati da allowlist argv adapter.
- Reviewer headless indipendente PROPOSED: ChatGPT/Claude/Grok/Perplexity non background; reviewer diverso solo agente CLI modello diverso.
- Heartbeat/report giornaliero GitHub, STOP_ALL automatico costo >€0 o modello fuori allowlist.
- Test riavvio EC2 ripresa checkpoint UNKNOWN mai dimostrato.
- Controllo quote reali: nessun limite misurato, non dichiarare valori.

## 3. Duplicazioni e owner unico
- Mission Router/Evidence Verifier/Cost-Quota/Recovery: script deterministico dispatcher/Muse; nessun LLM ripeta controlli.
- Source Validator: Perplexity; overlap Challenger Grok distinto: fonti vs conclusioni.
- Architecture Reviewer/Security Auditor: Claude; ChatGPT coordina, non rivede missione specificata.
- Jetpost/GitHub Integrator: Muse; altri non pubblicano.
- Python Engineer: OpenCode, Codex delicati; un esecutore per missione via lease.

## 4. Skill core
- Mission Router: input registro, output assegnazione lease, gate nessuna lease attiva, PASS nessuna doppia assegnazione N test, rollback lease scaduta, evidenza riga registro hash.
- Evidence Verifier: input report+hash, output PASS/FAIL, gate hash ricalcolato uguale, PASS hash+read-back GitHub/Jetpost, rollback missione non DONE, evidenza SHA256+read-back.
- Cost/Quota: input log/contatori, output STOP_ALL/OK, PASS costo €0/no 429 oltre soglia/modello allowlist, rollback blocca, evidenza log append-only.
- Recovery/Checkpoint: input checkpoint, output ripresa, PASS reboot simulato senza duplicati, rollback ultimo checkpoint valido.
- Python Engineer: gate worktree isolato+reviewer diverso, PASS test verdi/nessun protetto toccato, rollback git revert, evidenza commit hash.
- Sola lettura finché autorizzazione Luca/Muse.

## 5. Dove installarle
- Script deterministico: Router, Evidence Verifier, Cost/Quota, Recovery, Mission Scheduler.
- CLI/prompt agenti: Python Engineer, Repository Auditor, Documentation Engineer.
- Prompt conferma umana: Source Validator, Challenger, Architecture Reviewer, Security Auditor non headless.
- Jetpost/GitHub: registro/report fonte stato. MCP UNKNOWN non verificato.

## 6. Non LLM
Router, dedupe/lease, hash/read-back, quota/costi, STOP_ALL, retry/backoff, checkpoint/recovery, scheduling: controlli binari, LLM può sbagliare/allucinare.

## 7. Piano entro 2027-01-01
1 Deploy EC2 SHA256 tarball Muse, hash coincidente/test PASS.
2 E2E reale innocuo OpenCode Muse, exit 0/transcript/hash/read-back.
3 Prova isolamento/permessi Muse review Claude, scrittura fuori worktree rifiutata.
4 STOP_ALL/429 simulato/reboot Muse, stop immediato/ripresa checkpoint.
5 Allowlist modelli/verifica costi Muse approva Luca, modello fuori lista rifiutato/costo €0.
6 Scheduling 2-6/1 Muse solo dopo 1-5 PASS, un timer/nessun secondo watcher.
Se 1-5 fallisce, scheduling spento.

## 8. Sintesi
Prima skill: test isolamento filesystem. Prima eliminare: Gemini routing vacanza finché prova progetto senza billing. Rischio maggiore: scritture fuori worktree tool interni agenti o costi modello non-free. Non automatizzare DB/ledger/Champion/scheduler/backup, credenziali, probabilità/quote/selezioni.
