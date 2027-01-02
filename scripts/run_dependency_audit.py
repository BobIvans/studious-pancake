"""Strict pip-audit wrapper with narrowly scoped, expiring unfixed exceptions."""
from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "config" / "dependency_audit_policy.json"


def evaluate_report(
    report: dict[str, Any],
    policy: dict[str, Any],
    *,
    today: date,
) -> dict[str, Any]:
    """Fail on every finding except an exact, unfixable, unexpired policy entry."""
    exceptions = policy.get("exceptions")
    if policy.get("schema_version") != "dependency-audit-policy.v1" or not isinstance(
        exceptions, list
    ):
        return {"accepted": False, "errors": ["invalid dependency audit policy"], "accepted_exceptions": []}

    errors: list[str] = []
    accepted: list[str] = []
    seen_exceptions: set[tuple[str, str, str]] = set()
    for entry in exceptions:
        try:
            seen_exceptions.add(
                (
                    str(entry["package"]).lower(),
                    str(entry["version"]),
                    str(entry["advisory_id"]),
                )
            )
            expiry = date.fromisoformat(str(entry["expires_on"]))
            if expiry < today:
                errors.append(
                    f"expired exception: {entry['package']} {entry['version']} "
                    f"{entry['advisory_id']} (expired {expiry.isoformat()})"
                )
        except (KeyError, TypeError, ValueError):
            errors.append("malformed dependency audit exception")

    found: set[tuple[str, str, str]] = set()
    dependencies = report.get("dependencies")
    if not isinstance(dependencies, list):
        return {"accepted": False, "errors": ["pip-audit JSON missing dependencies"], "accepted_exceptions": []}

    for dependency in dependencies:
        if not isinstance(dependency, dict):
            errors.append("malformed dependency item in pip-audit report")
            continue
        name = str(dependency.get("name", "")).lower()
        version = str(dependency.get("version", ""))
        vulns = dependency.get("vulns", [])
        if not isinstance(vulns, list):
            errors.append(f"malformed vulnerability list for {name}@{version}")
            continue
        for vulnerability in vulns:
            if not isinstance(vulnerability, dict):
                errors.append(f"malformed vulnerability item for {name}@{version}")
                continue
            advisory = str(vulnerability.get("id", ""))
            fix_versions = vulnerability.get("fix_versions", [])
            key = (name, version, advisory)
            found.add(key)
            if not isinstance(fix_versions, list):
                errors.append(f"malformed fix_versions for {name}@{version}:{advisory}")
                continue
            if fix_versions:
                errors.append(
                    f"fixable vulnerability: {name}@{version} {advisory}; "
                    f"available fixes: {', '.join(map(str, fix_versions))}"
                )
                continue
            if key not in seen_exceptions:
                errors.append(f"unapproved unfixed vulnerability: {name}@{version} {advisory}")
                continue
            matched = next(
                (
                    item
                    for item in exceptions
                    if str(item.get("package", "")).lower() == name
                    and str(item.get("version", "")) == version
                    and str(item.get("advisory_id", "")) == advisory
                ),
                None,
            )
            if matched is None:
                errors.append(f"exception metadata missing for {name}@{version}:{advisory}")
            else:
                expiry = date.fromisoformat(str(matched["expires_on"]))
                if today <= expiry:
                    accepted.append(
                        f"{name}@{version} {advisory} (unfixed; expires {expiry.isoformat()})"
                    )

    unexpected = seen_exceptions - found
    if unexpected:
        errors.extend(
            f"stale exception no longer matches an audit finding: {name}@{version} {advisory}"
            for name, version, advisory in sorted(unexpected)
        )

    return {"accepted": not errors, "errors": errors, "accepted_exceptions": accepted}


def run_audit() -> int:
    command = [
        sys.executable,
        "-m",
        "pip_audit",
        "-r",
        str(ROOT / "requirements.lock"),
        "-r",
        str(ROOT / "requirements-dev.lock"),
        "--strict",
        "--format=json",
        "--progress-spinner",
        "off",
    ]
    completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    if completed.returncode not in (0, 1):
        print(completed.stderr, file=sys.stderr)
        print(f"pip-audit failed unexpectedly: exit={completed.returncode}", file=sys.stderr)
        return completed.returncode or 1
    try:
        report = json.loads(completed.stdout)
        policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        print(f"could not read pip-audit report or policy: {exc}", file=sys.stderr)
        if completed.stderr:
            print(completed.stderr, file=sys.stderr)
        return 2

    today = datetime.now(timezone.utc).date()
    result = evaluate_report(report, policy, today=today)
    for accepted in result["accepted_exceptions"]:
        print(f"SECURITY_EXCEPTION_ACCEPTED: {accepted}")
    for error in result["errors"]:
        print(f"SECURITY_AUDIT_BLOCKER: {error}", file=sys.stderr)
    if not result["accepted"]:
        return 1
    print(
        "Dependency audit policy passed: no fixable or unapproved vulnerabilities. "
        f"Temporary unfixed exceptions={len(result['accepted_exceptions'])}."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.parse_args()
    return run_audit()


if __name__ == "__main__":
    raise SystemExit(main())
