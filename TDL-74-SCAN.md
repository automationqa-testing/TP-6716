# TDL-74 — dev scan pointer

Jira: [TDL-74](https://testable.atlassian.net/browse/TDL-74)

Use **dev** after build `2e2cdf3f4` (PR #1396). Run a **new** scan each time.

| Branch | Use for |
|--------|---------|
| **`TDL-74`** | Jira step **1** (CIS N/A) |
| **`TDL-74-step2-iac-leaf`** | Jira step **2** (checkov skipped + kics done) |
| **`TDL-74-step3-failed-lane`** | Jira step **3** (presidio python lane fail — [RETEST-TDL-74-STEP3.md](./RETEST-TDL-74-STEP3.md)) |
| **`TDL-74-step1-semgrep-pii`** | Fix **A** (semgrep-pii nothing scanned) |

Repository: `automationqa-testing/TP-6716` — [RETEST-TDL-74.md](./RETEST-TDL-74.md)

Pass/fail criteria are only what Jira and [RETEST-TDL-74.md](./RETEST-TDL-74.md) state; fixture file intent is in [README.md](./README.md).