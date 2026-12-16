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
| Raw findings in `gitleaks.json` (HEAD) | **11** | **11** (findings can match; metric logic differs) |
| Distinct `RuleID` kinds | **4** (`aws-access-token`, `generic-api-key`, `jwt`, `password-assignment`) | same |
| `secret.hardcoded_count` / Hardcoded Secret Scan **value** | **11** | **4** (distinct rules only) |
| `*_PASSWORD` lines in evidence | **Present** (`password-assignment` on `DATABASE_PASSWORD`, `SERVICE_PASSWORD`, `ADMIN_PASSWORD`) | Absent or not counted toward metric |

**PASS:** `secret.hardcoded_count` (and Hardcoded Secret Scan display) = **11**, with **password-assignment** findings for the three `*_PASSWORD` assignments in `app/config.py`.

**FAIL (regression):** metric = **4** (or any value that equals distinct rule kinds only), or **0** / **N/A** when gitleaks ran with findings, or password-assignment rows missing while other secrets exist.

**Note:** Gate score uses `MAX(0, 100 − count × 50)` on this metric — with **11** secrets the score is **0** even when correct. This retest is about **count truth**, not a “passing” leaf score.

Evidence to capture: S3 `gitleaks.json` (finding count + `RuleID` / line list); taxonomy row **Hardcoded Secret Scan**; worker evidence row `secret.hardcoded_count`.

---

## Local probe (optional)

Uses `fixtures/tdl86/gitleaks-worker-probe.toml` (approximates worker config; **not** committed at repo root):

```bash
gitleaks detect --source app/config.py --config fixtures/tdl86/gitleaks-worker-probe.toml \
  --no-git --report-format json --report-path /tmp/gitleaks-head.json
```

Expect **11** findings and **4** distinct `RuleID` values. Checked-in snapshot: `fixtures/tdl86/gitleaks_head_probe.json`.

Do **not** add `.gitleaks.toml` at the repository root for this fixture.