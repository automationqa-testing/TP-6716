# TDL-51 — pip-audit pyproject.toml declared deps retest (dev)

Jira: [TDL-51](https://testable.atlassian.net/browse/TDL-51)

**Bug ([Whitebox] A4):** A Python repository with **only** `pyproject.toml` (no `requirements.txt` or lock file at repo root) showed pip-audit as **not applicable**, so the project received **no** dependency vulnerability result.

**Fix (decision 14 Dec):** Declared runtime packages from `[project] dependencies` are written to a requirements file in the task folder and pip-audit runs with `-r`. The customer project is not built and no shell is used. Versions resolve as **declared, not locked** (today’s index). Meta records `requirements_source: pyproject_declared`.

**Repository for this branch:** `automationqa-testing/TP-6716`  
**Branch:** `TDL-51`

---

## PA-1 (positive) — pyproject-only declared runtime deps — this branch

| Field | Value |
|--------|--------|
| Repository | `automationqa-testing/TP-6716` |
| Branch | **`TDL-51`** |
| Root dependency inputs | **`pyproject.toml` only** — `[project] dependencies` pins `certifi==2023.7.22` |
| Must **not** exist at repo root | `requirements.txt`, `requirements-dev.txt`, `constraints.txt`, `uv.lock`, `poetry.lock`, `requirements.lock` |
| `[project.optional-dependencies]` | May exist (`dev` tools); **not** part of runtime audit per ticket |

| Step | Action |
|------|--------|
| 1 | Scan branch **`TDL-51`** on dev (after TDL-46 / same runner path is on dev). |
| 2 | Open the **pip-audit** task and artifacts. |

**Expected (certifi 2023.7.22, live index/OSV as of scan):**

| Check | Value |
|--------|--------|
| Task status | **Completed** (not skipped, not N/A) |
| Packages audited | **1** |
| Vulnerable packages | **≥ 1** (certifi 2023.7.22 has known advisories) |
| `pip_audit_meta.json` | `requirements_source` = **`pyproject_declared`** |
| Lock quality | **Declared, not locked** (label in meta; may not appear on API/snapshot yet per ticket open items) |

**PASS:** Task **completed**, **packages audited = 1**, at least **one** vulnerable package for certifi, and meta shows **`pyproject_declared`** (and declared-not-locked semantics in `pip_audit_meta.json`).

**FAIL (regression):** pip-audit **not applicable** or skipped with **`no_requirements_or_lock_file`**, **0** packages audited, or **no** vulnerability result when certifi should be checked.

**FAIL (implementation):** Task **failed** because pinned `certifi==2023.7.22` could not be resolved (ranges should resolve for this oracle).

Evidence to capture: task status/reason; packages and vulnerable counts; S3 `pip_audit.json`, `pip_audit_meta.json` (`requirements_source`, declared-not-locked wording).

---

## Other ticket scenarios — not this branch

Use separate fixtures if you need to retest these (not covered by `TDL-51`):

| Scenario | Expected (per ticket) |
|----------|------------------------|
| Dynamic dependencies in pyproject | N/A with dedicated reason |
| Poetry-only dependency tables (no `[project].dependencies`) | N/A |
| Unreadable `pyproject.toml` | N/A |
| Every declared string skipped (options, local paths, URLs, unparseable) | N/A |
| Empty `[project].dependencies` | **Nothing to analyze** |
| Unresolvable version ranges | Task **failed** |

---

## Local reference (optional)

Runtime declare list only (mirrors what the worker should materialize for `-r`):

```bash
pip-audit -r <(printf '%s\n' 'certifi==2023.7.22')   # bash
# Windows PowerShell example:
Set-Content -Path .\_tdl51_declared.txt -Value 'certifi==2023.7.22'
pip-audit -r .\_tdl51_declared.txt
```

Do not add a committed `requirements.txt` on this branch; that would change the fixture away from pyproject-only.