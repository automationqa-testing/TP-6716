# TP-6723 — pip-audit dedup + OSV severity retest (dev)

Jira: [TP-6723](https://testable.atlassian.net/browse/TP-6723)

**Bug:** pip-audit findings were doubled (upstream duplicate rows in pip-audit 2.10.1 reports) and every finding was stored as **critical** because the parser had no severity from pip-audit.

**Fix on dev:** PR #1275 (deploy after 14 Dec per ticket) — dedupe advisories per package; severity from OSV; unknown when OSV has no rating.

**Repository for this branch:** `automationqa-testing/TP-6716`  
**Branch:** `TP-6723` (same oracle as `orc-known-findings` / `saravananpmp/orc-known-findings` `main`: `requirements.txt` pins `certifi==2023.7.22`).

---

## OSV-1 (known values) — this branch

| Step | Action |
|------|--------|
| 1 | Scan branch **`TP-6723`** |
| 2 | Open **pip-audit findings** for the run |

**Expected** (certifi 2023.7.22, live OSV as of ticket):

| Check | Value |
|--------|--------|
| pip-audit findings | **2** (PYSEC-2024-230 **low**, PYSEC-2026-4320 **critical**) |
| Known vulnerability count | **2** |
| Critical | **1** |
| Low | **1** |
| Unknown severity | **0** |

**PASS:** exactly **2** pip-audit findings **and** critical count = **1** **and** low count = **1**.

**FAIL:** **4** findings, **or** all findings critical, **or** critical count = **4**.

**Note:** Severities come from a public database and may change if an advisory is re-rated. If severities differ from the table but there are **2** findings and they are **not** both default-critical, record the values and **pass the count part**.

**Before fix (dev run `b23304ea`):** 4 findings, 4 critical; `sca.known_cve_count` and related counts were 4 (should be 2). Distinct CVE count was already correct at 1.

Evidence keys to compare: pip-audit finding rows; `sca.known_cve_count`, `sca.critical_cve_count`, `sca.high_cve_count`, `sca.medium_cve_count`, `sca.low_cve_count`, `sca.unknown_severity_cve_count`.

---

## OSV-2 (larger repo) — not this branch

| Field | Value |
|--------|--------|
| Repository | `automationqa-testing/twoLanguageRepos` |
| Branch | `PY_V312_JS_V20` (same as PA-3 of TP-6716) |

**PASS:** no duplicate row (same package, version, advisory id); critical + high + medium + low + unknown severity = known vulnerability count.

**FAIL:** same advisory twice for one package; or every vulnerability critical with unknown severity = 0 and more than 5 vulnerabilities.

---

## Local reference (this branch)

```bash
pip-audit -r requirements.txt
python3 -m pytest tests/test_tp6723_osv1_oracle.py -q
```

Fixtures under `fixtures/tp6723_osv1/` mirror a dev run (4 raw pip-audit rows, 2 distinct advisories, OSV severities). Run the oracle tests without pytest:

```bash
python3 -c "import tests.test_tp6723_osv1_oracle as t; t.test_osv1_raw_pip_audit_has_duplicate_rows(); t.test_osv1_two_distinct_advisories_per_certifi(); t.test_osv1_osv_fixture_severities_match_jira(); print('OK')"
```