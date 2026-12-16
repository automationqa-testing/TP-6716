# TDL-86 — gitleaks hardcoded-secret count retest (dev)

Jira: [TDL-86](https://testable.atlassian.net/browse/TDL-86) (B9)

**Bug:** `secret.hardcoded_count` counted **distinct gitleaks rule ids**, not distinct secrets. Plain `*_PASSWORD = "…"` assignments were not detected with the worker config shape from [TP-6680](https://testable.atlassian.net/browse/TP-6680).

**Fix (per TP-6680, not re-validated on dev yet):**

- `secret.hardcoded_count` = count of **distinct secrets** (SHA-256 of secret text; not stored in evidence).
- Worker passes its own commented `gitleaks.toml` (`--config`) with default rules + **password-assignment**; a repository root `.gitleaks.toml` does **not** replace it.
- Missing gitleaks report → **no** count row (not `0`).

**Repository for this branch:** `automationqa-testing/TP-6716`  
**Branch:** `TDL-86`

---

## B9 positive — this branch

| Field | Value |
|--------|--------|
| Repository | `automationqa-testing/TP-6716` |
| Branch | **`TDL-86`** |
| Planted secrets | `app/config.py` — **11** fake values, **4** gitleaks `RuleID` kinds with post-TP-6680 worker config |
| Other oracle areas | Unchanged from `main` (`requirements.txt`, imports, handlers, duplication, pip-audit) |

| Step | Action |
|------|--------|
| 1 | Scan branch **`TDL-86`** on dev after the TP-6680 worker deploy is on dev. |
| 2 | Open **gitleaks** task output and taxonomy **Hardcoded Secret Scan** / `secret.hardcoded_count`. |

**Expected (head / current-tree scan, gitleaks 8.18.2 worker config):**

| Check | After fix | Before fix (regression) |
|--------|-----------|-------------------------|
| gitleaks task | **Completed** with findings | May complete but wrong metric |
| Raw findings in `gitleaks.json` (HEAD, `app/config.py` only) | **11** | **11** (metric logic differs) |
| Raw findings (full branch HEAD) | **≥ 18** rows (deduped metric **18**) | — |
| Distinct `RuleID` kinds in oracle file | **4** (`aws-access-token`, `generic-api-key`, `jwt`, `password-assignment`) | same |
| `secret.hardcoded_count` (oracle file only) | **11** | **4** (distinct rules only) |
| `secret.hardcoded_count` (full branch) | **18** | **4** (distinct rules only) |
| `*_PASSWORD` lines in evidence | **Present** (`password-assignment` on `DATABASE_PASSWORD`, `SERVICE_PASSWORD`, `ADMIN_PASSWORD`) | Absent or not counted toward metric |

**PASS (oracle file only):** In `gitleaks.json`, rows with `File` ending in `app/config.py` dedupe to **11** distinct secrets; **password-assignment** on `DATABASE_PASSWORD`, `SERVICE_PASSWORD`, `ADMIN_PASSWORD`.

**PASS (full HEAD with PR #1304 acceptance fixtures):** Repository-wide distinct count = **18** (see table below). `secret.hardcoded_count` must use distinct secret text, not **4** rule kinds.

**FAIL (regression):** metric = **4** (distinct rule kinds only), **13** (+2 from committed probe JSON regression), **0** / **N/A** when gitleaks ran with findings, or password-assignment rows missing while other secrets exist.

**Note:** Gate score uses `MAX(0, 100 − count × 50)`. Full-branch score is **0** at 18 secrets; use path-local filters for score **50** / **0** checks (PR #1304).

Evidence to capture: S3 `gitleaks.json` (finding count + `RuleID` / line list); taxonomy row **Hardcoded Secret Scan**; worker evidence row `secret.hardcoded_count`.

Git-history oracle (TDL-85 on this branch): [fixtures/tdl85/RETEST-TDL-85.md](./fixtures/tdl85/RETEST-TDL-85.md).

---

## PR #1304 — hardcoded-secret acceptance (HEAD)

Fixtures under `fixtures/tdl86/acceptance/` (dummy values only). Do **not** commit gitleaks JSON under `fixtures/` — match text inflates scans.

| # | Scenario | Path | Path-local distinct secrets | Gate score if only these counted |
|---|----------|------|----------------------------|----------------------------------|
| 1 | Duplicate secret (`.env` + `config.yml`) | `fixtures/tdl86/acceptance/duplicate-secret/` | **1** | — |
| 2 | Env reference `password=${DB_PASSWORD}` | `fixtures/tdl86/acceptance/negative-env-reference/` | **0** | — |
| 3 | Placeholder `api_password=changeme` | `fixtures/tdl86/acceptance/negative-placeholder/` | **0** | — |
| 4 | Two `*_PASSWORD` assignments | `fixtures/tdl86/acceptance/two-password-assignments/` | **2** | **0** |
| 5 | One secret | `fixtures/tdl86/acceptance/gate-score-one-secret/` | **1** | **50** |
| 6 | Two secrets | `fixtures/tdl86/acceptance/gate-score-two-secrets/` | **2** | **0** |

**Manual dev check:** From S3 `gitleaks.json`, restrict to each path prefix; dedupe on `Secret` (or post-parser fingerprint). Negatives must contribute **0** to `secret.hardcoded_count`. Duplicate paths must contribute **1** total.

**Full-repo HEAD distinct (11 oracle + acceptance):** **18**  
= 11 (`app/config.py`) + 1 + 2 + 1 + 2 (acceptance positives).

---

## Local probe (optional)

Uses `fixtures/tdl86/gitleaks-worker-probe.toml` (approximates worker config; **not** committed at repo root):

```bash
gitleaks detect --source app/config.py --config fixtures/tdl86/gitleaks-worker-probe.toml \
  --no-git --report-format json --report-path /tmp/gitleaks-head.json
```

Expect **11** findings and **4** distinct `RuleID` values. Metadata manifest (no secret literals): `fixtures/tdl86/probe/oracle_manifest.json`.

Do **not** add `.gitleaks.toml` at the repository root for this fixture.