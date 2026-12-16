"""TDL-86 gitleaks oracle (this repo only — not the platform parser).

Validates the metadata manifest for the 11-secret B9 oracle and documents counts.
"""

from __future__ import annotations

import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures" / "tdl86"
ORACLE_MANIFEST = FIXTURE / "probe" / "oracle_manifest.json"

EXPECTED_FINDINGS = 11
EXPECTED_DISTINCT_RULES = 4
BUGGY_RULE_KIND_COUNT = 4
FIXED_SECRET_COUNT = 11


def test_oracle_manifest_eleven_findings_four_rule_kinds() -> None:
    manifest = json.loads(ORACLE_MANIFEST.read_text(encoding="utf-8"))
    assert manifest["expected_findings"] == EXPECTED_FINDINGS
    assert manifest["expected_distinct_rule_ids"] == EXPECTED_DISTINCT_RULES
    assert manifest["expected_distinct_secrets"] == FIXED_SECRET_COUNT
    rule_ids = set(manifest["rule_ids"])
    assert len(rule_ids) == EXPECTED_DISTINCT_RULES
    assert "password-assignment" in rule_ids


def test_b9_count_regression_documented() -> None:
    """Pre-TP-6680 parser used distinct RuleIDs; post-fix uses distinct secrets (11 here)."""
    assert BUGGY_RULE_KIND_COUNT == EXPECTED_DISTINCT_RULES
    assert FIXED_SECRET_COUNT == EXPECTED_FINDINGS
    assert FIXED_SECRET_COUNT > BUGGY_RULE_KIND_COUNT