# TDL-86 scan phase two (two distinct secrets)

After a **new** dev scan on phase one (`TDL-86` at `.env` + root `config.yml`) shows **Hardcoded Secret Detection = 50**:

1. Add this file at the repository root: `config-second-secret.yml` (same contents as here).
2. Commit, push, and run a **new** scan (after build `dff2a21ea` on dev).

**Expected:** Security Testing → Secret Detection → **Hardcoded Secret Detection** = **0**  
(`100 − 50 × 2` distinct secrets).

Phase-one placeholders (`password: ${DB_PASSWORD}`, `api_password: changeme`) must still not add extra distinct secrets.