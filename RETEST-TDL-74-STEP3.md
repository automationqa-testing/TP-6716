# TDL-74 step 3 — failed compliance language lane

Jira: [TDL-74](https://testable.atlassian.net/browse/TDL-74) · Fix **C** · Build `2e2cdf3f4` (PR #1396) on **dev**

**Branch:** `TDL-74-step3-failed-lane`  
**Repo:** `automationqa-testing/TP-6716`

## What to scan

| Item | Value |
|------|--------|
| Branch | **`TDL-74-step3-failed-lane`** |
| Repo trigger | `python/_tdl74_case_c_presidio_python_lane_fail.py` — **syntax error** → **presidio Python** task should **`failed`** |
| semgrep-pii | That file is listed in **`.semgrepignore`** so semgrep-pii **Python** and **TypeScript** lanes should still **complete** on clean logging |
| PII samples | **Removed** on this branch (no `pii_processor.py` / `user-service.ts`) so failures are **tool** errors, not PII **FAIL** findings |

## Preflight (same as main retest doc)

Do not accept taxonomy if **checkov** is `tool_not_ready:FAILED_STARTUP_CHECK`. Re-queue when IaC workers are healthy.

| Task | Expected on this branch |
|------|-------------------------|
| presidio **python** | **`failed`** (parse / tool error) |
| presidio **typescript** | **completed** |
| semgrep-pii **python** | **completed** (clean logging) |
| semgrep-pii **typescript** | **completed** (clean logging) |

If presidio Python still **completes**, treat as **not verified** and fall back to platform **single-lane injection** (presidio or semgrep-pii, one language).

## Jira step 3 oracle

**Expected when one lane fails:** compliance shows a **tool failure**, not **N/A** or **100** borrowed from the other language.

**FAIL (regression):** presidio lane **failed** but governance row shows **100** or **N/A** as if nothing ran; or only the successful language lane defines the score.

## Related

Full branch map: [RETEST-TDL-74.md](./RETEST-TDL-74.md)