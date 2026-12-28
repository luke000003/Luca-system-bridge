# Architecture

Bridge between Luca (owner), ChatGPT (architect/reviewer) and Muse (operational executor).
Flow: TASKS/ (specs) -> Muse executes in private workspace -> REPORTS/ + EVIDENCE/ (sanitized, hashed) -> ChatGPT reviews -> Luca decides gates.
PATCHES/ holds proposed diffs as text, never applied automatically. TESTS/ holds test definitions and results.
ChatGPT write access is NOT implied by Muse write access: each environment is authorized separately.
