# TDL-74 Test Repo

**Whitebox retest branch:** `automationqa-testing/TP-6716` → **`TDL-74`**. Scan steps and PASS criteria: [RETEST-TDL-74.md](./RETEST-TDL-74.md).

Test data for TDL-74 — false 100/clean scores verification.

## What this repo covers

| Case | Tool | File(s) | Expected result after fix |
|------|------|---------|--------------------------|
| A — no log calls | semgrep-pii | `python/helper.py`, `src/calculator.ts`, `src/string-utils.ts` | N/A (no log statements to scan → not false 100) |
| A — clean logging | semgrep-pii | `python/safe_logger.py`, `src/safe-logger.ts` | PASS (logging present, 0 PII found) |
| A — PII in logs | semgrep-pii | `python/pii_processor.py`, `src/user-service.ts` | FAIL (PII detected in log statements) |
| B | checkov CIS | `infra/main.tf` | N/A (no CIS check ran → not false 100) |
| C | presidio | `python/` + `src/` | Both lanes run; a failed lane removes score (not borrowed from clean lane) |
| D | IaC leaf status | `infra/main.tf` + `infra/k8s.yaml` | checkov-skipped shows "not applicable" (not "not_started") |

## Structure

```
src/           TypeScript source
  calculator.ts       — no logging (Case A: no log calls)
  string-utils.ts     — no logging (Case A: no log calls)
  safe-logger.ts      — logging without PII (Case A: clean logging)
  user-service.ts     — logging WITH PII (Case A: PII detection)
python/        Python source
  helper.py           — no logging (Case A: no log calls)
  safe_logger.py      — logging without PII (Case A: clean logging)
  pii_processor.py    — logging WITH PII (Case A: PII detection)
infra/         IaC files
  main.tf             — Terraform S3 bucket (Case B: no CIS checks)
  variables.tf        — Terraform variables
  k8s.yaml            — Kubernetes deployment (Case D: kics + checkov)
```

## Expected scan behaviour

### semgrep-pii (Case A)
| Scenario | Before TDL-74 fix | After TDL-74 fix |
|----------|-------------------|------------------|
| No files scanned (0 log calls) | false 100 / PASS | N/A |
| Files scanned, 0 PII found | PASS | PASS (unchanged) |
| Files scanned, PII found | FAIL | FAIL (unchanged) |

### checkov CIS (Case B)
| Scenario | Before TDL-74 fix | After TDL-74 fix |
|----------|-------------------|------------------|
| No CIS check ran | false 100 / PASS | N/A |
| CIS checks ran, 0 violations | PASS | PASS (unchanged) |

### IaC leaf status (Case D)
| Scenario | Before TDL-74 fix | After TDL-74 fix |
|----------|-------------------|------------------|
| checkov skipped + kics complete | status = `not_started` | status = `not applicable` |
