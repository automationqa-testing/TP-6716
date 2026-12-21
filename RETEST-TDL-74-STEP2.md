# TDL-74 step 2 — checkov skipped + kics completed

Jira step **2** (17 Dec comment). Parent: [RETEST-TDL-74.md](./RETEST-TDL-74.md)

**Branch:** `TDL-74-step2-iac-leaf`  
**Repository:** `automationqa-testing/TP-6716`

| Layout | Purpose |
|--------|---------|
| `infra/k8s.yaml` only | kics completes on Kubernetes YAML |
| No `infra/main.tf` / `variables.tf` | checkov has no Terraform/CloudFormation to scan → **skipped** |

**Expected:** empty IaC rows show **Not applicable**, not **Not started**.

Matches upstream commit `6e5c931` on `tdl-74-false-scores-test` (`tdl-74-case-d-iac-leaf` history).

---

## Preflight (required)

| Task | Must show | Fail the retest if |
|------|-----------|---------------------|
| **checkov** | **skipped** (no `.tf` / no CloudFormation to scan) | **failed** with `tool_not_ready:FAILED_STARTUP_CHECK` — worker never ran; fix platform, do not blame this branch |
| **kics** | **completed** | failed or skipped |
| **tfsec** | **skipped** `no_iac_files` | optional; expected on k8s-only layout |

**Taxonomy oracle (IaC Security → CIS Benchmark → CIS Compliance Gap):**

| Field | Pass |
|--------|------|
| Execution status | **Not applicable** (not **Not started**) |
| Result | **N/A** |
| Note | Not “Planned tasks did not start — no metric recorded” |

Only score step 2 after preflight passes.
