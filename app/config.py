# ORACLE FIXTURE — TDL-86 / B9 gitleaks head scan (app/config.py only).
# All values are fake / published examples; safe to commit.
#
# Planted for the worker gitleaks config after TP-6680 (default rules + password-assignment):
#   11 findings, 4 distinct RuleIDs, 11 distinct secret values.
# Before fix, secret.hardcoded_count used distinct RuleIDs → 4 for this file.
# After fix, secret.hardcoded_count uses distinct secret SHA-256 → 11.
#
# Measured with gitleaks 8.18.2 and fixtures/tdl86/gitleaks-worker-probe.toml (2026-12-16).

# aws-access-token ×2 (plus one AKIA-shaped value matched by generic-api-key)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_ACCESS_KEY_ID_B = "AKIAI44QH8DHBEXAMPLE"
AWS_ACCESS_KEY_ID_C = "AKIAIOSFODNN7EXAMP2"

# generic-api-key ×3
GENERIC_API_TOKEN = "api_key_0123456789abcdef0123456789abcdef"
GENERIC_API_TOKEN_B = "api_key_abcdef0123456789abcdef012345678"
GENERIC_API_TOKEN_C = "api_key_9876543210fedcba9876543210fedcba"

# jwt ×2
SESSION_JWT = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZGwtODYtMSIsIm5hbWUiOiJPcmFjbGUifQ.h79kYZ3X2vDb70klcXKxHnmYZpfBOL8yq5WRDaLNk7L"
SESSION_JWT_B = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZGwtODYtMiIsIm5hbWUiOiJPcmFjbGUifQ.8u40wFLrtXXcDnnUnQP_XwZ7TsuVrxAmf7a8s4Lf5yM"

# password-assignment ×3 (requires worker password-assignment rule; not a root .gitleaks.toml)
DATABASE_PASSWORD = "orch-planted-db-pass-01"
SERVICE_PASSWORD = "orch-planted-svc-pass-02"
ADMIN_PASSWORD = "orch-planted-adm-pass-03"

DATABASE_HOST = "localhost"
DATABASE_PORT = 5432