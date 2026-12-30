# OCI API Key — FINAL SECURITY GATE (READ-ONLY) — 30/12/2026

Verdetto: **READY WITH RESIDUAL RISK**
PAPER €0. Nessuna API Key, utente, policy, compartment, VM o altra risorsa creata in questa verifica. Nessuna modifica account OCI, scheduler, backup o infrastruttura. Nessun segreto in questo report.

Motivo del verdetto: il disegno è approvabile, ma due garanzie non sono dimostrabili oggi senza creare risorse (vietato in questa fase): (1) i nomi quota e la sintassi policy vanno validati sulla tenancy reale in fase di attivazione; (2) i test negativi sono analitici da documentazione Oracle, non eseguiti con una chiave reale. Inoltre l'account è in Free Trial: durante il trial le risorse a pagamento consumano credito, quindi "zero costi" è garantito solo dalla combinazione quota+allowlist, non dal solo stato account.

## 1. Account e Free Tier
- Stato verificato in precedenza via console (30/12/2026 ~11:04 CET): tenancy ltommasi43, home region eu-milan-1 (Italy Northwest/Milan), account Free Tier in Free Trial, nessun upgrade Pay-As-You-Go, nessuna spesa. Non riverificato in questa fase read-only senza browser: residuo dichiarato.
- Free Trial: credito US$300 fino a 30 giorni; le risorse a pagamento provisionate col credito vengono reclamate a fine trial se non si passa a PAYG. Durante il trial è quindi possibile provisionare risorse a pagamento consumando credito: il trial NON è un blocco tecnico anti-spesa.
- Always Free (home region, vita dell'account): A1.Flex 1.500 OCPU-hours + 9.000 GB-hours/mese = 2 OCPU/12 GB totali; fino a 2 VM.Standard.E2.1.Micro; block storage totale 200 GB (boot inclusi) + 5 backup; egress 10 TB/mese. Capacità non garantita (Out of host capacity già osservato a Milano su A1 2/12, A1 1/6 e Micro, tutti i fault domain). Idle reclaim possibile.
- Distinzione controlli: limiti Always Free = allowance gratuita; service limits = tetti Oracle per tenancy/region/AD; compartment quota = tetti impostati dall'admin, applicati al provisioning (hard); budget = soft limit, solo alert email valutati ogni 24h, NON blocca provisioning né spesa. Nessun hard cap in euro esiste in OCI: il blocco tecnico è solo per conteggio risorse (quota).

## 2. IAM — policy minima proposta per luca-oci-retry (NON creata)
Utente dedicato separato, gruppo dedicato, compartment dedicato luca-oracle-free contenente solo VCN/subnet target e la futura VM. Mai chiave sull'utente admin di Luca, mai tenancy-wide, nessun gruppo Administrators.

Permessi diretti (più stretti dei verbi manage/use, che includerebbero delete, power actions, move, update/resize, detach):
```
Allow group luca-oci-retry to {INSTANCE_CREATE, INSTANCE_INSPECT, INSTANCE_READ, INSTANCE_IMAGE_READ, VNIC_CREATE, VNIC_ATTACH, VNIC_READ, SUBNET_ATTACH, SUBNET_READ, VOLUME_INSPECT, VOLUME_READ} in compartment luca-oracle-free
```
- LaunchInstance richiede esattamente INSTANCE_CREATE + INSTANCE_IMAGE_READ + VNIC_CREATE + VNIC_ATTACH + SUBNET_ATTACH (documentazione Oracle Core Services). NSG e compute cluster esclusi: niente NETWORK_SECURITY_GROUP_* né COMPUTE_CLUSTER_*, quindi launch con NSG/cluster fallisce.
- Esclusi di proposito: INSTANCE_DELETE/UPDATE/MOVE/POWER_ACTIONS/CREATE_IMAGE/ATTACH_VOLUME/ATTACH_SECONDARY_VNIC (niente terminate, resize, stop, snapshot-immagine, volumi extra, seconda VNIC); VNIC_DELETE/DETACH/UPDATE; SUBNET_CREATE/DELETE/UPDATE; VOLUME_CREATE/DELETE/UPDATE (boot volume creato implicitamente da LaunchInstance entro quota block-storage); nessuna permission su users/groups/policies/compartments (IAM), usage-budgets/billing, quotas, load balancer, database, object storage, marketplace app-catalog.
- Confinamento: location = solo compartment luca-oracle-free; le policy OCI sono solo Allow (nessun deny), quindi il confinamento vale solo se l'utente non riceve altre policy/gruppi: gate di attivazione = audit gruppi/policy dell'utente dedicato prima di consegnare la chiave allo script.
- Sintassi a permessi diretti supportata da OCI; da validare in Policy Builder in attivazione. Fallback vietato senza nuova approvazione: manage instance-family / use virtual-network-family allargherebbero a delete/update/detach.

## 3. Hard limit — quota proposte (NON create)
Quota = hard limit a provisioning, applicate sopra i service limits; la più restrittiva vince. Budget non sostituisce quota.
```
zero compute-core quotas in tenancy
zero compute-memory quotas in tenancy
zero compute quotas in tenancy
set compute-core quota standard-a1-core-count to 2 in tenancy
set compute-core quota standard-a1-core-regional-count to 2 in tenancy
set compute-memory quota standard-a1-memory-count to 12 in tenancy
set compute-memory quota standard-a1-memory-regional-count to 12 in tenancy
set compute-core quota standard-e2-micro-core-count to 2 in tenancy
set compute quota vm-standard-e2-1-micro-count to 2 in tenancy
set block-storage quota total-storage-gb to 200 in tenancy
set block-storage quota backup-count to 5 in tenancy
zero block-storage quota total-replica-storage-gb in tenancy
zero vcn quota reserved-public-ip-count in tenancy
```
- Effetto: ogni altra shape compute (E3/E4/E5, GPU, bare metal oltre cap A1, ecc.) ha quota core/memory/instance-count zero: LaunchInstance fuori allowlist viene rifiutato dal control plane anche con chiave compromessa o script errato, anche durante il Free Trial.
- Scope: le quota AD-scoped si applicano per AD; le varianti regional-count chiudono il totale A1 a 2/12. eu-milan-1 ha un solo AD; il micro-count AD-scoped resta un residuo teorico se in futuro esistessero subnet del compartment in altre region (oggi nessuna, e l'utente non può crearne).
- Residui quantificati entro quota: chiave compromessa può al massimo creare A1 2/12 e/o 2 Micro con boot fino a 200 GB totali nel compartment = dentro envelope Always Free, costo €0, danno = occupazione quota/DoS del retry, non spesa. Egress oltre 10 TB/mese dalla VM è fuori dal perimetro chiave (rischio workload, mitigato da budget alert soft + monitoraggio).
- Gate obbligatorio prima di consegnare la chiave: nomi quota verificati contro Limits/Quotas della tenancy reale (i nomi sopra sono da reference Oracle e letteratura tecnica, non letti dalla tenancy ltommasi43), quota applicate e lette in read-back, budget alert €1 actual+forecast attivo come allarme (non come blocco).

## 4. Sicurezza API Key (procedura, nessuna chiave creata)
- RSA dedicata >=2048 bit, solo su utente luca-oci-retry; privata esclusivamente in Secure Vault, mai chat/GitHub/Jetpost/log/file nel repo; registrare solo fingerprint, data creazione, scadenza rotazione.
- Max 3 API key per utente: mantenere uno slot libero per rotazione senza downtime.
- Rotazione <=90 giorni o subito a sospetto: nuova chiave, test read-only (list instances compartment), switch script, verifica audit vecchia fingerprint, delete vecchia.
- Revoca immediata: delete API key da console/API da admin, stop script retry, audit eventi LaunchInstance del principal.
- Script host: chiave iniettata solo a runtime da Secure Vault, permessi file 600 se temporanea, cancellazione dopo uso; nessun segreto in variabili persistenti o cron.

## 5. Retry (specifica, non attivato)
- Allowlist hard-coded script: region eu-milan-1, compartment luca-oracle-free, subnet nota, shape solo VM.Standard.A1.Flex 1 OCPU/6 GB (resize a 2/12 solo con atto separato admin, la chiave non ha INSTANCE_UPDATE) oppure VM.Standard.E2.1.Micro, immagine Ubuntu platform, boot 50 GB, nome luca-milan-1 / luca-milan-micro-1, chiave SSH pubblica nota, IP pubblico effimero (reserved IP quota zero).
- Idempotenza: list instances nel compartment prima di ogni tentativo; se esiste VM provisioning/running con nome target, stop.
- Intervallo base 10 minuti + jitter 0-120s; HTTP 429 backoff 30 -> 60 minuti; massimo 144 tentativi/24h poi stop e report, rinnovo solo con ok di Luca.
- Retry solo su OutOfHostCapacity/capacity e 429 con backoff. Stop immediato su: successo, LimitExceeded/quota, NotAuthorized, errore immagine/subnet, shape fuori allowlist, VM già esistente, costo/uso >0 rilevato, risposta ambigua (prima list di verifica, mai secondo launch alla cieca).
- Log: timestamp, shape, fault domain, esito, request id; nessun segreto; alert solo successo o blocco reale.

## 6. Test negativi (analitici da documentazione, NON eseguiti: eseguirli richiede creare utente/chiave/policy, vietato in questa fase)
| Caso | Esito atteso | Base |
|---|---|---|
| Launch in altro compartment/root | NotAuthorized | policy location solo luca-oracle-free, nessuna altra policy (gate audit) |
| Launch shape a pagamento (es. E4/GPU) nel compartment | LimitExceeded quota zero | zero compute-core/memory/compute + allowlist quota A1/Micro |
| A1 oltre 2 OCPU o 12 GB (anche BM A1) | LimitExceeded | standard-a1-core/memory count + regional-count |
| Terza Micro | LimitExceeded | vm-standard-e2-1-micro-count = 2 |
| Boot+volumi oltre 200 GB | LimitExceeded | total-storage-gb = 200 |
| Reserved public IP | LimitExceeded / NotAuthorized | quota vcn reserved-public-ip-count zero, nessuna permission IP |
| Terminate/stop/resize VM | NotAuthorized | nessun INSTANCE_DELETE/POWER_ACTIONS/UPDATE |
| Creare subnet/VCN/NSG, seconda VNIC | NotAuthorized | nessun SUBNET_CREATE, NSG_*, INSTANCE_ATTACH_SECONDARY_VNIC |
| Modificare IAM/policy/utenti | NotAuthorized | nessuna permission identity |
| Modificare billing/budget/quota | NotAuthorized | nessuna permission usage-budgets/limits |
| Marketplace/paid image | NotAuthorized | nessun app-catalog; solo INSTANCE_IMAGE_READ platform |
| Quota esaurita da VM esistente | LimitExceeded, retry stop | idempotenza list + stop su LimitExceeded |
| Errore/risposta ambigua launch | stop, list verifica, nessun doppio launch | specifica retry sezione 5 |
| 429 | backoff 30-60 min, conteggio tentativi | specifica retry sezione 5 |

## 7. Rischi residui e gate di attivazione
1. Nomi quota e sintassi policy non validati sulla tenancy reale: validare in console/API read-only in attivazione, prima di consegnare la chiave. Se un nome quota non esiste, la quota corrispondente non protegge: BLOCKED finché non corretta.
2. Stato account Free Trial non riverificato oggi; durante il trial il credito coprirebbe eventuali risorse a pagamento fuori quota: quota+allowlist sono il blocco, budget è solo allarme 24h.
3. Test negativi analitici: dopo attivazione approvata, eseguire test negativi reali controllati (launch fuori compartment/shape a pagamento devono fallire) prima di avviare il retry autonomo.
4. Egress >10 TB/mese e idle reclaim: fuori perimetro chiave; monitoraggio costi e attività VM.
5. Chiave compromessa entro quota: max envelope Always Free occupato, €0, revoca delete + audit.

## Fonti Oracle
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm?Highlight=always
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/policieshow/Policy_Basics.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/quota_policy_syntax.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/sample_quotas.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/resourcequotas_topic-Compute_Quotas.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/access/working-with-console-passwords-and-API-keys.htm
- https://docs.oracle.com/en/solutions/oci-best-practices/track-and-manage-usage-and-cost1.html

## Decisione richiesta a Luca (non chiesta in questa fase)
Approvare o no in passo successivo esplicito: compartment dedicato + utente/gruppo luca-oci-retry + policy a permessi diretti + quota hard cap validate sulla tenancy + budget alert + API key in Secure Vault + test negativi reali + script retry allowlist max 144/24h. Finché non approva: nessuna risorsa, retry resta Cloud Shell fragile.
