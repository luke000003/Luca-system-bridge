# OCI API Key — verifica tecnica READ-ONLY — 30/12/2026

Verdetto: **READY FOR APPROVAL** solo con prerequisiti obbligatori sotto.
Se Luca richiede garanzia IAM-only senza quota/compartment dedicato: **BLOCKED**.
Nessuna chiave, utente, policy, VM o risorsa creata in questa verifica. PAPER €0, nessuna spesa, nessun PAYG.

## Stato verificato
- Tenancy ltommasi43, home region eu-milan-1, Free Tier.
- VM luca-milan-1 non creata: Out of host capacity A1 2/12, A1 1/6, AMD E2.1.Micro, tutti fault domain, 30/12/2026.
- Rete vcn-luca-milan / subnet-public-luca pronta, solo SSH 22 ingresso.
- Retry Cloud Shell fragile: se sessione chiude, retry si ferma.

## 1 Policy IAM minima proposta (da approvare, NON creata)
Utente dedicato separato `luca-oci-retry` in gruppo `luca-oci-retry`, compartment dedicato `luca-oracle-free` contenente solo subnet/VM target. Mai chiave su utente admin Luca.

```
Allow group luca-oci-retry to read instance-family in compartment luca-oracle-free
Allow group luca-oci-retry to manage instances in compartment luca-oracle-free where request.operation='LaunchInstance'
Allow group luca-oci-retry to use virtual-network-family in compartment luca-oracle-free where request.operation='LaunchInstance'
Allow group luca-oci-retry to read virtual-network-family in compartment luca-oracle-free
Allow group luca-oci-retry to read volume-family in compartment luca-oracle-free
```
Nota: LaunchInstance richiede INSTANCE_CREATE, INSTANCE_IMAGE_READ, VNIC_CREATE, VNIC_ATTACH, SUBNET_ATTACH (fonte Oracle Core Services). Sintassi/permessi specifici da validare in console Policy Builder prima di applicare; se `manage instances where operation` non basta, fallback più largo `manage instance-family` solo nel compartment dedicato, mai tenancy.

## 2 No provisioning a pagamento — limite onesto
IAM OCI non ha condizione affidabile verificata su shape/OCPU/memoria per LaunchInstance nelle variabili Core Services pubbliche (variabili supportate: target.image.id, target.boot-volume.kms-key.id, generali request.operation ecc.). Quindi IAM da sola NON garantisce zero paid: con manage instances nel compartment, una chiave compromessa/script errato potrebbe tentare shape a pagamento in quel compartment, salvo limiti account Free Tier/quota.
Prerequisiti obbligatori anti-spesa, da approvare insieme:
- Account resta Free Tier, nessun upgrade PAYG.
- Compartment dedicato vuoto salvo rete target.
- Quota policy root hard cap prima di dare chiave allo script, esempio da validare nomi quota in Limits/Quotas:
```
zero compute-core quotas in tenancy
zero compute-memory quotas in tenancy
zero compute quotas in tenancy
set compute-core quota standard-a1-core-count to 2 in tenancy
set compute-memory quota standard-a1-memory-count to 12 in tenancy
set compute-core quota standard-e2-micro-core-count to 2 in tenancy
set compute quota vm-standard-e2-1-micro-count to 2 in tenancy
set block-storage quota total-storage-gb to 200 in tenancy
zero vcn quota reserved-public-ip-count in tenancy
```
- Script allowlist hard-coded: region eu-milan-1, shape solo VM.Standard.A1.Flex 1/6 poi resize max 2/12 oppure VM.Standard.E2.1.Micro, boot 50GB, subnet nota, nome luca-milan-1/micro, idempotenza list prima.
- Budget alert €0/€1 actual+forecast se disponibile senza PAYG; controllo costi giornaliero.
Senza quota verificata attiva: BLOCKED, non consegnare chiave a script.

## 3 Chiave sicura, conservazione, rotazione
- Generazione solo dopo autorizzazione esplicita successiva di Luca.
- RSA 2048+ generata in ambiente Muse, privata mai in chat/Git/Jetpost/log; solo Secure Vault / secret store con accesso minimo, file temporaneo 600 se indispensabile, cancellazione dopo import.
- Pubblica caricata su utente dedicato; registrare solo fingerprint, user OCID, tenancy OCID, region, data creazione, scadenza rotazione.
- Rotazione max 90 giorni o subito se sospetto: nuova chiave, test read-only, switch script, verifica audit vecchia fingerprint inutilizzata, delete vecchia. Max 3 API key per utente OCI: mantenere slot libero.
- Revoca emergenza: delete API key da console, stop script, audit eventi.
- Mai chiave admin Luca, mai token in repo pubblico.

## 4 Comandi/API necessari
Read/idempotenza:
```
oci compute instance list --compartment-id <comp> --all
oci compute shape list --compartment-id <comp> --availability-domain <ad>
oci network subnet get --subnet-id <subnet>
oci limits quota list --compartment-id <tenancy>
oci usage-api usage-summary request-summarized-usages ... (se permesso, altrimenti console Cost Analysis)
```
Launch solo allowlist:
```
oci compute instance launch --compartment-id <comp> --availability-domain <ad> --shape VM.Standard.A1.Flex --shape-config '{"ocpus":1,"memoryInGBs":6}' --image-id <ubuntu-arm64> --subnet-id <subnet> --assign-public-ip true --boot-volume-size-in-gbs 50 --display-name luca-milan-1 --metadata '{"ssh_authorized_keys":"<pubkey>"}'
# alternativa Micro x86 image separata
oci compute instance launch ... --shape VM.Standard.E2.1.Micro --display-name luca-milan-micro-1 ...
```
Resize A1 1/6 -> 2/12 solo dopo VM running e quota/costi verificati, autorizzazione Luca inclusa nel piano se approvata.

## 5 Retry backoff, limiti, arresto
- Intervallo base 10 min, jitter 0-120s; su 429 backoff 30->60 min; max 144 tentativi/24h poi stop e report; rinnovo solo con ok Luca.
- Stop immediato successo VM provisioning/running; stop su LimitExceeded, NotAuthorized, quota, image/subnet error, costo >0, shape fuori allowlist, VM già esistente.
- Riprova solo OutOfHostCapacity / capacity / 429 con backoff.
- Log timestamp, shape, fault domain, esito, nessun segreto; alert solo successo/blocco reale.

## 6 Costi e Always Free verificati
Fonte Oracle Always Free Resources: home region only; A1.Flex primi 1.500 OCPU-hours + 9.000 GB-hours/mese = 2 OCPU/12GB Always Free tenancy; fino 2 AMD E2.1.Micro; boot min 47GB, block totale 200GB; idle reclaim possibile.
Trial credit separato non è autorizzazione a spendere. PAYG vietato senza nuova autorizzazione. Capacità non garantita.

Fonti:
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm?Highlight=always+free
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/policieshow/Policy_Basics.htm

## Decisione richiesta a Luca
Approvare o no, in un unico passo successivo esplicito: utente dedicato + compartment dedicato + quota hard cap + API key in Secure Vault + script retry allowlist 24h max. Finché non approva: nessuna risorsa, retry resta Cloud Shell fragile.
