# PR #1304 hardcoded-secret acceptance (HEAD scan)

Dummy values only. Paths below are **additive** to the B9 oracle in `app/config.py` (11 distinct secrets unchanged).

| Scenario | Path | Expected distinct secrets (path-local) | Notes |
|----------|------|----------------------------------------|--------|
| Duplicate same secret | `duplicate-secret/` | **1** | Same value in `.env` and `config.yml` → dedupe to one |
| Env var reference | `negative-env-reference/` | **0** | `password=${DB_PASSWORD}` not a real secret |
| Placeholder | `negative-placeholder/` | **0** | `api_password=changeme` not counted |
| Two password assignments | `two-password-assignments/` | **2** | Separate `*_PASSWORD` values |
| Gate score 50 | `gate-score-one-secret/` | **1** | `MAX(0, 100 − 1 × 50) = 50` |
| Gate score 0 (two secrets) | `gate-score-two-secrets/` | **2** | `MAX(0, 100 − 2 × 50) = 0` |

**Full-repository HEAD scan (after fix):** distinct `secret.hardcoded_count` = **18**  
(11 oracle + 1 duplicate + 2 two-password + 1 gate-one + 2 gate-two; negatives contribute **0**).

Filter `gitleaks.json` by `File` path prefix to verify each row in the table.

Do **not** store gitleaks JSON probe output under `fixtures/` — it embeds match text and inflates the scan.