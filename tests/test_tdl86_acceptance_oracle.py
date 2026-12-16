"""PR #1304 acceptance fixture layout (paths and expected path-local counts)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "fixtures" / "tdl86" / "acceptance"

ACCEPTANCE = {
    "duplicate-secret": 1,
    "negative-env-reference": 0,
    "negative-placeholder": 0,
    "two-password-assignments": 2,
    "gate-score-one-secret": 1,
    "gate-score-two-secrets": 2,
}

ORACLE_DISTINCT = 11
FULL_HEAD_DISTINCT = ORACLE_DISTINCT + sum(ACCEPTANCE.values())


def test_acceptance_paths_exist() -> None:
    for name in ACCEPTANCE:
        assert (ROOT / name).is_dir(), name


def test_full_head_distinct_eighteen() -> None:
    assert FULL_HEAD_DISTINCT == 18