# TDL-85 — git-history hardcoded secrets (same branch: `TDL-86`)

Use branch **`TDL-86`** on `automationqa-testing/TP-6716`. History coverage is **not** in acceptance fixtures under `fixtures/tdl86/acceptance/` (HEAD-only scenarios).

## What history contains

| Commit (on `TDL-86`) | `app/config.py` at that revision |
|------------------------|----------------------------------|
| `46cfcbc` (main) | **3** planted secrets including `AWS_SECRET_ACCESS_KEY` (AWS docs example) |
| `38a02ae` and later | **11-secret** B9 oracle (replaces 3-secret file); `AWS_SECRET_ACCESS_KEY` **removed from HEAD** |

## Expected (history / `secret.history_count`)

After fix (distinct secret values, not rule kinds):

- History scan should report at least **`wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`** (and other pre-oracle values) from commits before the TDL-86 oracle landing.
- **`secret.history_count`** is populated from `gitleaks-history.json`; combine with HEAD `secret.hardcoded_count` only at the gate display layer — do not double-count the same secret text across HEAD and history when verifying dedupe.

## Preserve

- Do not rewrite git history on this branch.
- Do not add secrets to `fixtures/tdl86/probe/` JSON snapshots or other non-source paths that would pollute HEAD scans.

Evidence: S3 `gitleaks-history.json`, taxonomy history portion of **Hardcoded Secret Scan**, `secret.history_count` metric row.