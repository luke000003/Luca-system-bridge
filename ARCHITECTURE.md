# Architecture

```
Luca (owner, gates) <-> ChatGPT (architect/reviewer)
        ^                         |
        |                    TASKS/ specs
        v                         v
Muse (executor, private workspace) -> REPORTS/ + EVIDENCE/ (sanitized, hashed)
PATCHES/ proposed diffs as text, never auto-applied. TESTS/ definitions + results.
```

The private LUCA SYSTEM workspace is the system of record. This public repository holds only sanitized coordination artifacts: task specs, reports, patch proposals, test plans/results and evidence hashes/manifests.
