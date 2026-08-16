from __future__ import annotations

from pathlib import Path
from typing import Any


SEVERITIES = ["critical", "high", "medium", "low"]


def write_markdown_report(scan_result: dict[str, Any], output: str | Path) -> Path:
    output_path = Path(output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_markdown(scan_result), encoding="utf-8")
    return output_path


def render_markdown(scan_result: dict[str, Any]) -> str:
    findings = scan_result["findings"]
    counts = {severity: 0 for severity in SEVERITIES}
    for finding in findings:
        counts[finding["severity"]] += 1

    lines = [
        "# PrivacyGraph Scan Report",
        "",
        f"Repository: `{scan_result['repo']}`",
        f"Python files scanned: {scan_result['files_scanned']}",
        "",
        "## Summary",
        "",
        "| Severity | Count |",
        "| --- | ---: |",
    ]
    for severity in SEVERITIES:
        lines.append(f"| {severity.title()} | {counts[severity]} |")

    semgrep = scan_result.get("semgrep", {})
    lines.extend(
        [
            "",
            "## Semgrep Taint Scan",
            "",
            f"- Status: {semgrep.get('status', 'unknown')}",
            f"- Executable: `{semgrep.get('executable') or 'not found'}`",
            f"- Exit code: {semgrep.get('exit_code') if semgrep.get('exit_code') is not None else 'n/a'}",
            f"- Findings: {len(semgrep.get('findings') or [])}",
        ]
    )
    if semgrep.get("error"):
        lines.append(f"- Error: {semgrep['error']}")
    if semgrep.get("stderr"):
        diagnostic = str(semgrep["stderr"]).replace("\r", "").strip()
        if diagnostic:
            lines.append(f"- Diagnostic: `{diagnostic[:300]}`")

    lines.extend(["", "## Findings", ""])
    if not findings:
        lines.append("No PII findings detected.")
        return "\n".join(lines) + "\n"

    for index, finding in enumerate(findings, start=1):
        lines.extend(
            [
                f"### {index}. {finding['pii_type']} ({finding['severity'].title()})",
                "",
                f"- Location: `{finding['relative_path']}:{finding['line']}`",
                f"- Match: {finding['match_type']} (`{finding['evidence_preview']}`)",
                f"- Validator confirmed: {'yes' if finding['validator_confirmed'] else 'no'}",
                f"- Flow trace: {_flow_trace(finding)}",
                f"- Fix suggestion: {_fix_suggestion(finding)}",
                "",
            ]
        )

    return "\n".join(lines) + "\n"


def _flow_trace(finding: dict[str, Any]) -> str:
    flow = finding.get("flow")
    if not flow:
        return "not observed"
    source = flow["source"]
    sink = flow["sink"]
    if source == sink:
        return f"Direct exposure at `{sink}`"
    return f"Propagated flow: `{source}` -> `{sink}`"


def _fix_suggestion(finding: dict[str, Any]) -> str:
    if finding.get("flow"):
        return "Remove the PII from the sink, or mask/encrypt it before the sink call."
    if finding["match_type"] == "field_name":
        return "Review the field usage and avoid sending or logging raw personal data."
    return "Store only the minimum necessary value and protect it before logging or sharing."
