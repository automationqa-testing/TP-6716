# TDL-74 fix A — semgrep-pii, nothing scanned

Ticket fix **A** (`semgrep_pii_parser.py` — no count when no file scanned). Not listed in the 17 Dec three-step comment; use for regression on false **100** on PII in log statements.

Parent: [RETEST-TDL-74.md](./RETEST-TDL-74.md)

**Branch:** `TDL-74-step1-semgrep-pii`  
**Repository:** `automationqa-testing/TP-6716`

Removes Python/TypeScript modules that contain **logging / PII scan targets** (`helper.py`, `pii_processor.py`, `safe_logger.py`, `safe-logger.ts`, `user-service.ts`). Keeps `infra/` and non-logging `src/` / `python/test_helper.py`.

**Expected after fix:** PII in Log Statements → **N/A** / not measured, **not** score **100**.

Matches upstream commit `07c1202` on `tdl-74-false-scores-test` branch `tdl-74-step1-semgrep-pii`.