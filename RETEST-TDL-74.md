# TDL-74 — false 100 / clean results retest (dev)

Jira: [TDL-74](https://testable.atlassian.net/browse/TDL-74) (related: TDL-47)

**Bug:** Some governance rows still show **100** or **clean** when nothing was measured (semgrep-pii, checkov CIS, failed compliance language lane, IaC leaf status).

**Fix on dev (per Jira, 17 Dec 2026):** Build `2e2cdf3f4`, includes PR #1396. **Retest with a new scan** — old scan results do not change.

**Repository for this branch:** `automationqa-testing/TP-6716`  
**Branch:** `TDL-74`

**Fixture content:** Matches commit `42e7bd9` on [`automationqa-testing/tdl-74-false-scores-test`](https://github.com/automationqa-testing/tdl-74-false-scores-test) branch `tdl-74-false-scores-test` (`python/`, `src/`, `infra/`). Case-level notes are in [README.md](./README.md) on this branch.

---

## Jira retest steps (17 Dec comment)

Run each step on **dev** after the deploy above, with a **new** scan.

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

| Action | Scan branch **`TDL-74`** (this branch has `infra/main.tf` and `infra/k8s.yaml`). |

**Expected:** empty IaC rows show **Not applicable**, not **Not started**.

**Note:** “No infrastructure-as-code found” should appear only when a scanner was **skipped**, not when every scanner **completed** and no check applied (per Jira).

---

### 3. Multi-language; presidio or semgrep-pii fails for one language

**Jira status:** not yet verified at time of comment.

| Action | This branch is multi-language (`python/` + `src/`) but does **not** by itself force a failed language lane. |

**Expected when one lane fails:** compliance shows a **tool failure**, not **N/A** or **100**.

**Upstream fixture note (separate repo):** commit `534e335` on `tdl-74-case-c-failed-lane` states that the platform team must **inject a single-lane failure** to verify Case C. Retest step 3 may require that injection in addition to scanning this branch.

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