# TDL-86 — dev gate retest (branch pair)

Jira: TDL-86 (B9). Use **dev** after PR #1304 deploy; run a **new** scan each time.

| Branch | Scan | Gate: Security Testing → Secret Detection → **Hardcoded Secret Detection** |
|--------|------|-------------------------------------------------------------------------------|
| **`TDL-86-step6`** | Step 6 — one distinct secret in `.env` + `config.yml` only | **50** |
| **`TDL-86-step7`** | Step 7 — same as step 6 plus second password line in `config.yml` | **0** |

This repository version intentionally has **no** `RETEST-TDL-86.md`, `scan-phase-two/`, `fixtures/tdl86/`, or `tests/test_tdl86_gitleaks_oracle.py` so documentation and tests do not add extra gitleaks findings.

Do not add `.gitleaks.toml` at the repository root (worker supplies config).