# Evidence policy

Allowed: SHA-256 hashes, sanitized manifests (counts, timestamps, statuses), commit SHAs, test summaries.
Forbidden: raw datasets, database extracts, ledger rows, credentials, tokens, cookies, personal data, bookmaker data, sensitive logs.

Every evidence file names its task, date, producing environment and the hash algorithm. Hashes must be recomputable from the delivered files.
