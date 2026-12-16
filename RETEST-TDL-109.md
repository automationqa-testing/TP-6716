# TDL-109 — coverage-py `python -m pip` network egress retest (dev)

Jira: [TDL-109](https://testable.atlassian.net/browse/TDL-109) — **[Whitebox] pip network block (coverage-py) — TDL-71 #1**

**Found by:** Prajith's Medium benchmark ([TDL-71](https://testable.atlassian.net/browse/TDL-71)), document *Medium_Benchmark_Platform_Issues_All_Languages.docx* (14 Dec 2026, bench on dev **v1.0.31**), issue **#1 (Python)**. Bench-only workaround: **Yes** (`--fix-pip-egress`) — the bench treated `python -m pip install` the same as `pip install`.

---

## What was wrong

`coverage-py` must install the customer repository's dependencies before it can run tests. It installs them with **`python -m pip install`**. The platform network rule only allowed internet access for a command that starts with plain **`pip install`**, so this form was blocked and the install failed.

**Impact:** `coverage-py` failed for any repo with a root `requirements.txt` or `pyproject.toml` (most real repos).

**Fix (platform):** Allow `python -m pip install` in the shared whitebox egress rule — `shared/whitebox/egress_classes.py` (commit **8b01c534**, 26 Nov).

**Why the benchmark still showed the bug:** The bench ran on application **v1.0.31** (18 Nov), **before** the fix.

---

## Ready for test (16 Dec 2026)

| Field | Value |
|--------|--------|
| Environment | **dev** |
| Deploy | 15 Dec 2026, 20:30 UTC — application **v1.0.82** (`dff2a21`); whitebox images built from this release |
| Fix on dev | `python -m pip install\|download` allowed (how the coverage-py runner invokes pip) |

This playbook branch lives in **`automationqa-testing/TP-6716`**, branch **`TDL-109`**. The **whitebox scan target** is the Python repo from Prajith's TDL-71 resource matrix (REPOS_USED), **not** this playbook repo.

---

## Scan target (positive retest)

| Field | Value |
|--------|--------|
| Repository | **`prajithtestable/networkx-testable-r3`** (GitHub) |
| Branch | **default** (`main`) |
| Dependency surface | Root **`pyproject.toml`** (no root `requirements.txt`) — triggers `python -m pip install` during coverage-py |
| Platform | **dev**, after **v1.0.82** deploy |
| Bench workaround | **Do not** use `--fix-pip-egress` for this retest |

| Step | Action |
|------|--------|
| 1 | Start a **whitebox** scan of **`prajithtestable/networkx-testable-r3`** on **default branch** on **dev**. |
| 2 | Open the **coverage-py** task: status, **log**, and **report**. |
| 3 | Compare behavior with issue **#1** in the TDL-71 benchmark document (pre-fix: pip network block on `python -m pip install`). |

**Expected**

- Dependency install succeeds **without** the bench `--fix-pip-egress` workaround.
- Tests run after install.
- Task log shows **`python -m pip install`** completing (no network / connection error for that step).
- Coverage report has **real per-file line coverage** (not empty).

**PASS when**

- Log shows **`python -m pip install`** completing successfully.
- Report has real content (per-file line coverage, findings, or other normal coverage-py output).
- Task status matches what actually happened (completed with real report, or failed for a **non–pip-egress** reason you can document).

**FAIL when**

- Install fails with a **network or connection** error (pip egress block / same class of failure as TDL-71 #1).
- Task **completed** with an **empty** or **partial** coverage report.
- Task failed at dependency install due to blocked **`python -m pip`**.

---

## Evidence to capture

- Scan id and dev application version (**v1.0.82** or later).
- **coverage-py** task status and failure reason (if any).
- Log excerpt: `python -m pip install` (success vs network error).
- Report artifact: per-file coverage lines or proof the report is non-empty.
- Note explicitly that **`--fix-pip-egress` was not used**.

---

## Platform fix reference (not re-tested in this repo)

| Item | Value |
|------|--------|
| File | `shared/whitebox/egress_classes.py` |
| Commit | `8b01c534` (26 Nov) — `python -m pip install\|download` egress |
| Confirmed in dev code | read at dev `bba3c554e` (15 Dec 2026) |

---

## Local sanity (optional, off-platform)

Cloning the scan target does **not** reproduce the egress rule; this only verifies the repo is testable locally:

```bash
git clone https://github.com/prajithtestable/networkx-testable-r3.git
cd networkx-testable-r3
python -m pip install -e ".[default,test]"
python -m pytest networkx/tests/test_import.py -q
```

Use platform scan results as the source of truth for **PASS/FAIL**.