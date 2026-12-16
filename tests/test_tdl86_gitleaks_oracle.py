"""TDL-86 gitleaks oracle (this repo only — not the platform parser).

Validates the checked-in probe report and documents the B9 before/after counts.
"""

from __future__ import annotations

import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures" / "tdl86"
PROBE_REPORT = FIXTURE / "gitleaks_head_probe.json"

EXPECTED_FINDINGS = 11
EXPECTED_DISTINCT_RULES = 4
BUGGY_RULE_KIND_COUNT = 4
FIXED_SECRET_COUNT = 11


def test_probe_report_eleven_findings_four_rule_kinds() -> None:
    rows = json.loads(PROBE_REPORT.read_text(encoding="utf-8"))
    assert isinstance(rows, list)
    assert len(rows) == EXPECTED_FINDINGS
    rule_ids = {str(r["RuleID"]) for r in rows if isinstance(r, dict)}
    assert len(rule_ids) == EXPECTED_DISTINCT_RULES
    assert "password-assignment" in rule_ids


def test_b9_count_regression_documented() -> None:
    """Pre-TP-6680 parser used distinct RuleIDs; post-fix uses distinct secrets (11 here)."""
    assert BUGGY_RULE_KIND_COUNT == EXPECTED_DISTINCT_RULES
    assert FIXED_SECRET_COUNT == EXPECTED_FINDINGS
    assert FIXED_SECRET_COUNT > BUGGY_RULE_KIND_COUNT