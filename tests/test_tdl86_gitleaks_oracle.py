"""TDL-86 repo oracle for dev verification (PR #1304) — not the platform parser."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHASE_ONE_SECRET = "Qa9vTr4mLp2x"
PHASE_TWO_EXTRA = "Zk7wNe3sBq8d"


def test_phase_one_files_present() -> None:
    env = (ROOT / ".env").read_text(encoding="utf-8")
    yml = (ROOT / "config.yml").read_text(encoding="utf-8")
    assert f"DB_PASSWORD={PHASE_ONE_SECRET}" in env.replace(" ", "")
    assert f"db_password: {PHASE_ONE_SECRET}" in yml
    assert "password: ${DB_PASSWORD}" in yml
    assert "api_password: changeme" in yml


def test_app_config_has_no_planted_secrets() -> None:
    text = (ROOT / "app" / "config.py").read_text(encoding="utf-8")
    assert "AKIA" not in text
    assert "api_key_" not in text
    assert "orch-planted" not in text
    assert "eyJhbGci" not in text


def test_phase_two_snippet_on_branch() -> None:
    phase_two = (ROOT / "scan-phase-two" / "config-second-secret.yml").read_text(encoding="utf-8")
    assert f"api_password: {PHASE_TWO_EXTRA}" in phase_two


def test_no_committed_gitleaks_probe_report() -> None:
    probe = ROOT / "fixtures" / "tdl86" / "gitleaks_head_probe.json"
    assert not probe.exists(), "Remove gitleaks JSON probes from the repo — they inflate scans"