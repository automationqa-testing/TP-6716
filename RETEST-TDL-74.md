# TDL-74 — false 100 / clean results retest (dev)

Jira: [TDL-74](https://testable.atlassian.net/browse/TDL-74) (related: TDL-47)

**Bug:** Some governance rows still show **100** or **clean** when nothing was measured (semgrep-pii, checkov CIS, failed compliance language lane, IaC leaf status).

**Fix on dev (per Jira, 17 Dec 2026):** Build `2e2cdf3f4`, includes PR #1396. **Retest with a new scan** — old scan results do not change.

**Repository:** `automationqa-testing/TP-6716`

## Which branch to scan

You **cannot** cover every Jira step with branch **`TDL-74` alone**. Use one branch per scenario:

| Jira step / fix | Branch | Fixture difference |
|-----------------|--------|--------------------|
| **1** — IaC present, no CIS check applies (fix **B**) | **`TDL-74`** | `infra/main.tf` + `infra/k8s.yaml`, multi-language `python/` + `src/` |
| **2** — checkov **skipped**, kics **completed** (fix **D**) | **`TDL-74-step2-iac-leaf`** | **`infra/k8s.yaml` only** (no Terraform) |
| **3** — multi-language; one presidio / semgrep-pii lane **fails** (fix **C**) | **`TDL-74-step3-failed-lane`** | Clean `python/` + `src/`; **`python/_tdl74_case_c_presidio_python_lane_fail.py`** fails **presidio Python** (see [RETEST-TDL-74-STEP3.md](./RETEST-TDL-74-STEP3.md)) |
| Fix **A** — semgrep-pii, nothing scanned (not in the 17 Dec three bullets) | **`TDL-74-step1-semgrep-pii`** | Removes PII/logging sources so semgrep-pii has no log statements to scan |

Fixture lineage: [`tdl-74-false-scores-test`](https://github.com/automationqa-testing/tdl-74-false-scores-test) @ `42e7bd9`, plus matching deltas from `tdl-74-case-d-iac-leaf` / `tdl-74-case-c-failed-lane` / `tdl-74-step1-semgrep-pii`. Case notes on **`TDL-74`**: [README.md](./README.md).

---

## Jira retest steps (17 Dec comment)

Run each step on **dev** after the deploy above, with a **new** scan.

### Preflight (required — do not accept taxonomy if this fails)

In the run JSON / Excel task sheet, **before** reviewing taxonomy:

| Task | Branch `TDL-74` | Branch `TDL-74-step2-iac-leaf` |
|------|-----------------|--------------------------------|
| **checkov** | **completed** or **skipped** with a normal skip reason | **skipped** (e.g. no Terraform to scan) — **not** `tool_not_ready:FAILED_STARTUP_CHECK` |
| **kics** | **completed** | **completed** |
| **tfsec** | **completed** | **skipped** `no_iac_files` is OK (k8s-only fixture) |

If **checkov** shows **`FAILED_STARTUP_CHECK`**, stop: that is a **platform/worker** issue, not a pass/fail on the fixture. Re-queue after checkov is healthy.

On **`TDL-74`**, `infra/main.tf` is the upstream **minimal S3** layout (no CIS-applicable checks), with `infra/k8s.yaml` for kics.

### 1. IaC present, no CIS check applies

| Action | Scan this repo, branch **`TDL-74`**. |
|--------|--------------------------------------|

**Expected (IaC Security → CIS Benchmark → CIS Compliance Gap):**

| Field | Expected |
|--------|-----------|
| Value | no value |
| Result | **N/A** |
| Status | **Not applicable** |
| Note | **Nothing to analyze for this classification — N/A** |

**FAIL (regression):** false **100** / clean when no CIS check ran, or status **Not started** when checkov, kics, and tfsec have all **completed**.

---

### 2. checkov skipped and kics completed

**Jira status:** not yet exercised at time of comment.

| Action | Scan branch **`TDL-74-step2-iac-leaf`** (`infra/k8s.yaml` only — checkov should skip, kics completes). |

**Expected:** empty IaC rows show **Not applicable**, not **Not started**.

**Note:** “No infrastructure-as-code found” should appear only when a scanner was **skipped**, not when every scanner **completed** and no check applied (per Jira).

---

### 3. Multi-language; presidio or semgrep-pii fails for one language

**Jira status:** not yet verified at time of comment.

| Action | Scan branch **`TDL-74-step3-failed-lane`**. Details: [RETEST-TDL-74-STEP3.md](./RETEST-TDL-74-STEP3.md). |

**Expected when one lane fails:** compliance shows a **tool failure**, not **N/A** or **100**.

**Fixture note:** Presidio **Python** should **`failed`** on the intentional syntax-error file (PII samples removed so lanes are not semantic FAIL). If presidio still completes, use platform **single-lane injection** as fallback.

---

## Not changed (per Jira)

The IaC rows under **Static Code Analysis** keep their earlier status when all scanners completed, because kics and tfsec findings are not counted into them.

---

## Code-fix map (for evidence)

| Area | Expected after fix |
|------|---------------------|
| A — semgrep-pii, nothing scanned | **N/A** / not measured, not false **100** |
| B — checkov CIS, no CIS check ran | no false **100** row |
| C — presidio, any language lane failed | not measured / tool failure, not **100** from another lane |
| D — checkov skipped + kics complete | **Not applicable**, not **not_started** |

See [README.md](./README.md) tables for per-file Case A–D intent on this fixture.