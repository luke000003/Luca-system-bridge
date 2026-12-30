# OCI ZERO-COST RISK CLOSURE — FINAL VALIDATION (READ-ONLY) — 30/12/2026

Verdetto: **BLOCKED**
PAPER €0. Nessuna API Key, utente, policy, compartment, quota, VM o altra risorsa creata. Nessuna modifica account OCI, scheduler, backup o infrastruttura. Nessun segreto in questo report.

Motivo BLOCKED, non ZERO-COST GUARANTEE VERIFIED e non READY WITH RESIDUAL RISK:
1. Riverifica console account ltommasi43 NON eseguita in questa fase: il subagent operativo non ha accesso browser live. Ultima verifica console nota: 30/12/2026 ~11:04 CET, Free Tier in Free Trial, eu-milan-1, nessun PAYG/spesa; tentativi VM fino ~12:59 CET Out of host capacity, elenco istanze vuoto a quel momento. Scadenza credito, risorse attuali e consumi attuali restano UNKNOWN finché il parent non riverifica in console read-only: stato trial/credito residuo e data fine, region, istanze/volumi/IP/VCN esistenti, Cost Analysis/usage.
2. Garanzia economica assoluta €0 non dimostrabile in OCI: nessun hard cap in euro; budget = soft limit con alert, non blocca provisioning/spesa. Durante Free Trial US$300/30 giorni risorse a pagamento possono consumare credito; carta non addebitata salvo upgrade secondo Oracle, ma questo non è un blocco tecnico anti-provisioning. Dopo trial senza upgrade restano solo Always Free e risorse paid vengono reclamate; con upgrade PAYG uso sopra Always Free viene addebitato.
3. Nomi quota/sintassi policy validati solo su catalogo/documentazione Oracle pubblica, non sulla tenancy reale ltommasi43. Test negativi reali non eseguiti perché richiedono utente/chiave/policy, vietati senza autorizzazione successiva.

## 1. Account e condizioni
- Tenancy ltommasi43, home region eu-milan-1 (Italy Northwest/Milan), Free Tier/Free Trial verificati in console 30/12/2026 ~11:04 CET (evidenza precedente, non riverifica attuale).
- Rete preparata in precedenza: VCN vcn-luca-milan, subnet-public-luca, solo SSH TCP 22 in ingresso oltre ICMP predefinito. VM luca-milan-1 / luca-milan-micro-1 non create per Out of host capacity A1 2/12, A1 1/6, E2.1.Micro tutti fault domain; retry Cloud Shell fragile attivo a ~12:59 CET, stato attuale UNKNOWN.
- Free Trial: US$300 fino a 30 giorni, spendibile su servizi OCI eleggibili; fine trial account attivo, Always Free resta, paid provisionate col credito reclamate salvo upgrade. Data esatta scadenza credito ltommasi43: UNKNOWN, da console.
- Always Free home region: A1.Flex 1.500 OCPU-hours + 9.000 GB-hours/mese = 2 OCPU/12 GB totali; fino 2 VM.Standard.E2.1.Micro; block storage totale 200 GB boot inclusi + 5 backup; egress 10 TB/mese secondo evidenza precedente. Capacità non garantita, idle reclaim possibile dopo 7 giorni sotto soglie.
- PAYG: nessun impegno, addebito uso sopra Always Free. Upgrade mai autorizzato, mai cliccato nelle evidenze note.

## 2. Tabella rischi economici
| Rischio | Controllo tecnico | Garanzia €0? |
|---|---|---|
| Shape compute a pagamento nel compartment retry | quota zero compute-core/memory/compute salvo A1/Micro cap, se nomi validi su tenancy | Condizionata a validazione tenancy |
| A1 oltre 2/12 o terza Micro | quota AD-scoped cap; eu-milan-1 1 AD oggi, ricontare AD | Condizionata; se AD aumentano cap si moltiplica senza request.ad |
| Storage oltre 200 GB / backup oltre 5 | total-storage-gb 200, backup-count 5 | Condizionata a nomi tenancy |
| Reserved public IP | quota vcn reserved-public-ip-count zero, nessuna permission IP | Condizionata |
| Ephemeral public IP, VCN/subnet esistenti | allowlist script, nessuna permission create rete | Dentro Always Free se VM dentro envelope |
| Egress oltre 10 TB/mese | nessun quota egress nel disegno; budget alert soft | NO garanzia tecnica; rischio workload, monitoraggio |
| Immagini marketplace/paid, Object/DB/LB altri servizi | nessuna permission IAM retry; quota solo famiglie compute/block/vcn-IP | IAM blocca retry user, non admin Luca/altri principal |
| Trial credito consumato da risorse fuori compartment/admin | quota solo compartment dedicato | NO; serve audit tenancy e disciplina admin |
| Upgrade PAYG accidentale | nessuna permission billing/IAM retry | Retry user no; admin sì, fuori perimetro chiave |
| Budget OCI | soft limit, alert | NO hard cap, mai usarlo come blocco |

Conclusione economica: OCI non offre hard cap euro. Zero costi è ottenibile solo come combinazione account non-PAYG + quota validate/applicate/read-back + IAM minimo + allowlist script + audit tenancy + monitoraggio egress/costi. Non dichiarabile garanzia assoluta oggi.

## 3. IAM policy proposta validata su documentazione, NON creata
Utente/gruppo dedicati luca-oci-retry, compartment dedicato luca-oracle-free, mai admin Luca, mai tenancy-wide.
```
Allow group luca-oci-retry to {INSTANCE_CREATE, INSTANCE_INSPECT, INSTANCE_READ, INSTANCE_IMAGE_READ, VNIC_CREATE, VNIC_ATTACH, VNIC_READ, SUBNET_ATTACH, SUBNET_READ, VOLUME_INSPECT, VOLUME_READ} in compartment luca-oracle-free
```
Matrice: LaunchInstance richiede INSTANCE_CREATE+INSTANCE_IMAGE_READ+VNIC_CREATE+VNIC_ATTACH+SUBNET_ATTACH. Esclusi INSTANCE_DELETE/UPDATE/MOVE/POWER_ACTIONS/CREATE_IMAGE/ATTACH_VOLUME/ATTACH_SECONDARY_VNIC, VNIC_DELETE/DETACH/UPDATE, SUBNET_CREATE/DELETE/UPDATE, VOLUME_CREATE/DELETE/UPDATE, NSG/cluster, identity/IAM, billing/budget, quotas/limits, marketplace/app-catalog, database/object/load-balancer. Policy OCI solo Allow: confinamento valido solo se audit conferma nessun altro gruppo/policy. Sintassi permessi diretti da validare Policy Builder/tenancy in attivazione; fallback manage/use vietato senza nuova approvazione.

## 4. Quote proposte, NON create
```
zero compute-core quotas in compartment luca-oracle-free
zero compute-memory quotas in compartment luca-oracle-free
zero compute quotas in compartment luca-oracle-free
zero block-storage quotas in compartment luca-oracle-free
zero vcn quota reserved-public-ip-count in compartment luca-oracle-free
set compute-core quota standard-a1-core-count to 2 in compartment luca-oracle-free where request.region = eu-milan-1
set compute-memory quota standard-a1-memory-count to 12 in compartment luca-oracle-free where request.region = eu-milan-1
set compute-core quota standard-e2-micro-core-count to 2 in compartment luca-oracle-free where request.region = eu-milan-1
set compute quota vm-standard-e2-1-micro-count to 2 in compartment luca-oracle-free where request.region = eu-milan-1
set block-storage quota total-storage-gb to 200 in compartment luca-oracle-free where request.region = eu-milan-1
set block-storage quota backup-count to 5 in compartment luca-oracle-free where request.region = eu-milan-1
```
Scope catalogo Oracle: A1 core/memory, E2 micro core/count, total-storage-gb = Availability Domain; backup-count, reserved-public-ip-count = Regional. eu-milan-1 1 AD oggi. Gate: leggere nomi/limiti reali tenancy, applicare solo dopo autorizzazione, read-back, ricontare AD periodicamente.

## 5. Retry e chiave, specifica non attivata
Allowlist eu-milan-1, compartment/subnet noti, A1 1/6 oppure Micro, Ubuntu platform, boot 50 GB, IP effimero, idempotenza list prima. 10 min + jitter 0-120s; 429 backoff 30-60 min; max 144/24h; stop successo, LimitExceeded, NotAuthorized, quota, costo/uso >0, VM esistente, risposta ambigua con list verifica senza doppio launch. RSA dedicata >=2048 solo luca-oci-retry, privata solo Secure Vault, mai chat/Git/Jetpost/log, rotazione <=90 giorni, revoca immediata delete key + stop script + audit.

## 6. Test eseguiti / non eseguiti
Eseguiti read-only/analitici: revisione evidenze precedenti e revisione 2 security gate, catalogo Oracle Free Tier/Always Free/budget soft/quota scope, matrice IAM, tabella rischi, verifica HEAD GitHub e whoami Jetpost.
NON eseguiti: riverifica console account/credito/risorse/consumi (serve browser parent), validazione nomi quota su tenancy, Policy Builder, test negativi reali fuori compartment/shape paid/IAM/billing/quota, launch qualsiasi. Esiti attesi analitici: fuori compartment NotAuthorized; paid shape LimitExceeded quota zero; oltre cap LimitExceeded; IAM/billing/quota NotAuthorized; ambiguo stop+list; 429 backoff.

## Fonti Oracle consultate 30/12/2026
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm?Highlight=always+free
- https://docs.oracle.com/en/solutions/oci-best-practices/track-and-manage-usage-and-cost1.html
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/quota_policy_syntax.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/resourcequotas_topic-Compute_Quotas.htm
- https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/resourcequotas_topic-Block_Volume_Quotas.htm
- https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm

## Sblocco richiesto prima decisione Luca
Parent/browser: riverifica console read-only ltommasi43 eu-milan-1 trial/credito scadenza/risorse/consumi, nessuna modifica. Poi aggiornare questo report con evidenza datata. Solo dopo Luca decide su compartment+utente+policy+quota validate+budget alert+key Secure Vault+test negativi reali+retry 144/24h. Finché BLOCKED: nessuna chiave, nessun provisioning.
