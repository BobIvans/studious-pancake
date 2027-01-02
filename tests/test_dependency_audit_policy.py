from __future__ import annotations

from datetime import date

from scripts.run_dependency_audit import evaluate_report

POLICY = {
    "schema_version": "dependency-audit-policy.v1",
    "exceptions": [
        {
            "package": "pillow",
            "version": "13.0.0",
            "advisory_id": "GHSA-rr9w-vmjp-9cg9",
            "expires_on": "2027-01-09",
            "reason": "temporary upstream release wait",
        }
    ],
}


def report(*vulns: dict[str, object]) -> dict[str, object]:
    return {
        "dependencies": [
            {"name": "pillow", "version": "13.0.0", "vulns": list(vulns)}
        ]
    }


def test_exact_unfixed_pillow_exception_is_visible_and_bounded() -> None:
    result = evaluate_report(
        report({"id": "GHSA-rr9w-vmjp-9cg9", "fix_versions": []}),
        POLICY,
        today=date(2027, 1, 2),
    )
    assert result["accepted"] is True
    assert len(result["accepted_exceptions"]) == 1
    assert result["errors"] == []


def test_any_published_fix_makes_exception_fail_closed() -> None:
    result = evaluate_report(
        report(
            {
                "id": "GHSA-rr9w-vmjp-9cg9",
                "fix_versions": ["13.1.0"],
            }
        ),
        POLICY,
        today=date(2027, 1, 2),
    )
    assert result["accepted"] is False
    assert any("fixable vulnerability" in item for item in result["errors"])


def test_wrong_version_cannot_use_exception() -> None:
    policy = {
        **POLICY,
        "exceptions": [{**POLICY["exceptions"][0], "version": "13.0.1"}],
    }
    result = evaluate_report(
        report({"id": "GHSA-rr9w-vmjp-9cg9", "fix_versions": []}),
        policy,
        today=date(2027, 1, 2),
    )
    assert result["accepted"] is False


def test_expired_exception_fails_closed() -> None:
    result = evaluate_report(
        report({"id": "GHSA-rr9w-vmjp-9cg9", "fix_versions": []}),
        POLICY,
        today=date(2027, 1, 10),
    )
    assert result["accepted"] is False
    assert any("expired exception" in item for item in result["errors"])


def test_unknown_unfixed_vulnerability_fails_closed() -> None:
    result = evaluate_report(
        report({"id": "GHSA-new-issue", "fix_versions": []}),
        POLICY,
        today=date(2027, 1, 2),
    )
    assert result["accepted"] is False
    assert any("unapproved unfixed" in item for item in result["errors"])


def test_stale_exception_fails_closed() -> None:
    result = evaluate_report(
        {"dependencies": []},
        POLICY,
        today=date(2027, 1, 2),
    )
    assert result["accepted"] is False
    assert any("stale exception" in item for item in result["errors"])
