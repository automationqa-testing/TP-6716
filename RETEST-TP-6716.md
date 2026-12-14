# TP-6716 — pip-audit retest (dev)

Jira: [TP-6716](https://testable.atlassian.net/browse/TP-6716)

**Bug:** On dev, pip-audit audited 0 packages because it could not create its cache under the job `HOME` (`/tmp` without sticky bit). The runner then treated a missing report as success.

**Fix (deployed to dev 14 Dec):** PRs #1272 and #1274 — cache via `--cache-dir` in the task folder, fail when no report is written, skip when there is no requirements or lock file at repo root.

This repository is the **PA-1 / PA-2** fixture (same role as `saravananpmp/orc-known-findings`). **PA-3** still uses `automationqa-testing/twoLanguageRepos`, branch `PY_V312_JS_V20`.

---

## PA-1 (positive) — branch `orc-known-findings`

| Field | Value |
|--------|--------|
| Repository | `automationqa-testing/TP-6716` |
| Root dependency file | `requirements.txt` pins `certifi==2023.7.22` |
| Steps | Scan branch `orc-known-findings`, open the pip-audit task |
| **PASS** | Task **completed**, **packages audited = 1**, **vulnerable packages = 1** (certifi 2023.7.22) |
| **FAIL** | Task failed, or 0 packages audited, or 0 vulnerable packages |

Local sanity check (optional):

```bash
pip-audit -r requirements.txt
```

---

## PA-2 (nothing to audit) — branch `pa-2-no-requirements-or-lock`

No root files among: `requirements.txt`, `requirements-dev.txt`, `constraints.txt`, `uv.lock`, `poetry.lock`, `requirements.lock`.

| Steps | Scan this branch, open the pip-audit task |
| **PASS** | Task **skipped**, reason `no_requirements_or_lock_file`, **no** pip-audit evidence rows |
| **FAIL** | Task completed with packages/vulnerabilities (e.g. 185 packages from the scanner image) |

### Local setup (optional)

```bash
cd orc-known-findings
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
pip-audit -r requirements.txt
```

Create/publish the PA-2 branch (from `orc-known-findings`):

```bash
git checkout orc-known-findings
git checkout -b pa-2-no-requirements-or-lock
git rm requirements.txt
git commit -m "PA-2: remove requirements.txt for pip-audit skip test"
```

`pyproject.toml` may remain; it is not in the skip list above.

---

## PA-3 (lock file) — different repository

| Field | Value |
|--------|--------|
| Repository | `automationqa-testing/twoLanguageRepos` |
| Branch | `PY_V312_JS_V20` (lock file, ~157 packages) |
| **PASS** | Task **completed**, packages audited **between 150 and 157** |
| **FAIL** | 0 packages audited, or task failed |

Not covered by this repo.

---

## Verified on dev (ticket)

Run `b23304ea` — PA-1 on `saravananpmp/orc-known-findings` `main`.