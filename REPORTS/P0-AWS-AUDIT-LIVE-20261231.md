# P0 AUDIT AWS LIVE — 31/12/2026 05:55-06:10 CET

Verdict: PARTIAL
PAPER €0 — NO PAID — NO BET

## AWS VERIFIED
- Free Plan, scadenza 30/06/2027
- Crediti $180.00 ($100 iniziali + $80 attività Amplify/DynamoDB/Lambda/Budget, 4/7; attività EC2 $20 in corso)
- Usato $0, dovuto $0
- Upgrade eseguito t4g.micro -> t4g.small, 2 vCPU / 2048 MiB, running, controlli superati
- IP pubblico 16.16.107.54
- EBS 20 GiB cifrato
- Security group: solo SSH 22 da 0.0.0.0/0, nessuna porta agente pubblica
- IAM: 0 utenti; MFA root NON registrata — rischio alto, azione Luca

## HOST VERIFIED
- Ubuntu 24.04.3, RAM 1.8 GiB, swap 2 GiB, disco 35%
- git 2.43, python 3.12, node 22.24
- Tailscale luca-ponte-aws 100.107.193.12, nessun peer visibile in audit
- SSH password: no
- fail2ban/ufw: inactive
- SSH pubblico non ristretto per rischio lockout

## AGENTI
- OpenCode 2.7.0: task reale PASS, provider free deepseek-v4.1-flash-free, workspace isolato, rollback verificato
- Goose 1.64.0: BLOCKED, no provider configured

## BLOCCHI / PROSSIME AZIONI
1. MFA root AWS da registrare da Luca.
2. Goose provider free da configurare senza costi.
3. Restrizione SSH pubblico dopo prova accesso Tailscale da iPhone.
4. Hardening fail2ban/ufw.
5. Attività EC2 $20 in corso, tetto crediti $200.

Nessun segreto in questo report. Nessun Paid/PAYG/spesa.
