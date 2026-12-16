# TDL-86 — hardcoded-secret count retest on dev (PR #1304)

Jira: [TDL-86](https://testable.atlassian.net/browse/TDL-86) (B9)  
Related fix: [TP-6680](https://testable.atlassian.net/browse/TP-6680) / PR #1304

**Do not use old scans.** After dev deploy **build `dff2a21ea`** (rolled out ~16 Dec 01:56 IST), run a **new** scan. Earlier runs keep pre-fix metric behavior.

**Environment:** dev — https://dev-app.testable.cloud  
**Not on QA** (24 Nov build; pods not running at time of writing).

**Repository:** `automationqa-testing/TP-6716`  
**Branch:** `TDL-86`

This branch is a **minimal secret fixture**: no other planted secrets (`app/config.py` is clean). Do **not** commit gitleaks JSON probes under `fixtures/` — they embed match text and inflate the scan.

Worker supplies `--config` (commented `gitleaks.toml` with **password-assignment**). Do **not** add `.gitleaks.toml` at the repository root.

---

## Phase one — one distinct secret (duplicate locations)

| File | Content role |
|------|----------------|
| `.env` | `DB_PASSWORD=Qa9vTr4mLp2x` |
| `config.yml` | `db_password: Qa9vTr4mLp2x` (same value as `.env`) |
| `config.yml` | `password: ${DB_PASSWORD}` — reference; **must not count** |
| `config.yml` | `api_password: changeme` — placeholder; **must not count** |

| Step | Action |
|------|--------|
| 1 | Use branch **`TDL-86`** as committed (phase-one files only). |
| 2 | Commit if needed, **push**, start a **new** whitebox scan on **dev**. |
| 3 | Open gate: **Security Testing → Secret Detection → Hardcoded Secret Detection**. |

**Expected (after fix):** score **50** — one distinct secret although it appears twice; plain password assignment is detected.

**Before fix:** plain `DB_PASSWORD=…` / `db_password:` style lines were not found → wrong score / not detected.

**Regression (rule-kind counting):** two findings with the same rule but one secret must **not** collapse to a single “kind” in a way that hides the real distinct-secret count; here only **one** secret exists.

---

## Phase two — two distinct secrets

| Step | Action |
|------|--------|
| 1 | Add root file `config-second-secret.yml` with `api_password: Zk7wNe3sBq8d` (see `scan-phase-two/` on this branch). Keep phase-one `.env` and `config.yml` unchanged (placeholders stay). |
| 2 | Commit, **push**, **new** scan on dev. |

**Expected (after fix):** **Hardcoded Secret Detection** score **0** (`100 − 50 × 2` distinct secrets).

**Before fix:** two secrets found under the same rule counted as **one** → score **50** instead of **0**.

---

## Evidence to capture (each scan)

- Run id and commit SHA  
- gitleaks task status and S3 `gitleaks.json` (if available)  
- Taxonomy: **Hardcoded Secret Detection** (Security Testing) value and PASS/FAIL  
- Optional: **Static Code Analysis → Hardcoded Secret Scan** raw `secret.hardcoded_count` if shown  

---

## Local check (optional)

From repo root with gitleaks 8.18.2 and worker-shaped config `fixtures/tdl86/gitleaks-worker-probe.toml`:

```bash
gitleaks detect --source . --config fixtures/tdl86/gitleaks-worker-probe.toml \
  --no-git --report-format json --report-path /tmp/gitleaks-head.json
```

Do not commit `/tmp/gitleaks-head.json` or copies under `fixtures/`.