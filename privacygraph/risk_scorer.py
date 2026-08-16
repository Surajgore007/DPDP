from __future__ import annotations

from typing import Any


SEVERITY_ORDER = ["critical", "high", "medium", "low"]


def score_finding(finding: dict[str, Any], suppress_fixtures: bool = True) -> str:
    """Assign a severity to a finding based on its properties.

    When *suppress_fixtures* is ``True`` (the default), findings in test or
    fixture files are automatically downgraded to ``"low"``.  Pass ``False``
    to preserve the true severity — useful for self-test validation.
    """
    if suppress_fixtures and finding.get("is_test_or_fixture"):
        return "low"

    if finding.get("flow"):
        if finding.get("validator_confirmed"):
            return "critical"
        return "high"

    return "medium"


def apply_scores(
    findings: list[dict[str, Any]],
    suppress_fixtures: bool = True,
) -> list[dict[str, Any]]:
    """Score and sort findings by severity.

    Mutates each finding in-place by adding a ``"severity"`` key, then
    returns the list sorted by (severity, path, line, pii_type).
    """
    for finding in findings:
        finding["severity"] = score_finding(finding, suppress_fixtures=suppress_fixtures)
    return sorted(
        findings,
        key=lambda item: (
            SEVERITY_ORDER.index(item["severity"]),
            item["relative_path"],
            item["line"],
            item["pii_type"],
        ),
    )

