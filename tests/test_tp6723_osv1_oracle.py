"""TP-6723 OSV-1 oracle checks (this repo only — not the platform parser).

The pip-audit dedup + OSV severity fix lives in the platform worker (PR #1275).
This branch holds the scan fixture and documents what dev must store after the fix.
"""

from __future__ import annotations

import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent.parent / "fixtures" / "tp6723_osv1"


def _advisory_keys(vuln: dict) -> frozenset[str]:
    keys: set[str] = set()
    if vuln.get("id"):
        keys.add(str(vuln["id"]))
    for alias in vuln.get("aliases") or []:
        keys.add(str(alias))
    return frozenset(keys)


def _dedupe_keys_per_package(pip_audit: dict) -> dict[tuple[str, str], set[frozenset[str]]]:
    out: dict[tuple[str, str], set[frozenset[str]]] = {}
    for dep in pip_audit.get("dependencies") or []:
        if not isinstance(dep, dict):
            continue
        pkg = str(dep.get("name", ""))
        ver = str(dep.get("version", ""))
        slot = (pkg, ver)
        seen = out.setdefault(slot, set())
        for v in dep.get("vulns") or []:
            if isinstance(v, dict):
                seen.add(_advisory_keys(v))
    return out


def _github_severity(osv_record: dict) -> str | None:
    db = osv_record.get("database_specific")
    if isinstance(db, dict):
        sev = db.get("severity")
        if isinstance(sev, str) and sev:
            return sev.upper()
    return None


def test_osv1_raw_pip_audit_has_duplicate_rows() -> None:
    data = json.loads((FIXTURE / "pip_audit.json").read_text(encoding="utf-8"))
    vulns = data["dependencies"][0]["vulns"]
    assert len(vulns) == 4


def test_osv1_two_distinct_advisories_per_certifi() -> None:
    data = json.loads((FIXTURE / "pip_audit.json").read_text(encoding="utf-8"))
    by_pkg = _dedupe_keys_per_package(data)
    keys = by_pkg[("certifi", "2023.7.22")]
    # Two advisories; pip-audit 2.10.1 duplicates each (4 rows).
    assert len(keys) == 2
    flat = {k for group in keys for k in group}
    assert "PYSEC-2024-230" in flat
    assert "PYSEC-2026-4320" in flat


def test_osv1_osv_fixture_severities_match_jira() -> None:
    blob = json.loads((FIXTURE / "pip_audit_osv.json").read_text(encoding="utf-8"))
    adv = blob.get("advisories") or {}
    low = _github_severity(adv["GHSA-248v-346w-9cwc"])
    crit = _github_severity(adv["GHSA-6q48-6c7w-9gw2"])
    assert low == "LOW"
    assert crit == "CRITICAL"