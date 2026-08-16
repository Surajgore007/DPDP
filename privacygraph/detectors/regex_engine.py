from __future__ import annotations

import re
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any, Callable

import yaml

from privacygraph.detectors.validators import VALIDATORS
from privacygraph.walker import FileInfo


@dataclass(frozen=True)
class Detector:
    id: str
    category: str
    regex: str | None
    validator: str | None
    field_name_patterns: list[str]
    context_keywords: list[str]
    severity_base: str


def load_detectors(path: str | Path | None = None) -> list[Detector]:
    if path is None:
        text = files("privacygraph.detectors").joinpath("detectors.yaml").read_text()
    else:
        text = Path(path).read_text(encoding="utf-8")
    raw_detectors = yaml.safe_load(text) or []
    return [Detector(**item) for item in raw_detectors]


def scan_file(file_info: FileInfo, detectors: list[Detector] | None = None) -> list[dict[str, Any]]:
    active_detectors = detectors or load_detectors()
    content = file_info.path.read_text(encoding="utf-8", errors="ignore")
    lines = content.splitlines()
    findings: list[dict[str, Any]] = []

    for detector in active_detectors:
        findings.extend(_regex_findings(file_info, lines, detector))
        findings.extend(_field_name_findings(file_info, lines, detector))

    return _deduplicate(findings)


def scan_files(files_to_scan: list[FileInfo], detectors: list[Detector] | None = None) -> list[dict[str, Any]]:
    active_detectors = detectors or load_detectors()
    findings: list[dict[str, Any]] = []
    for file_info in files_to_scan:
        findings.extend(scan_file(file_info, active_detectors))
    return findings


def scan_files_iter(
    files_to_scan: list[FileInfo],
    detectors: list[Detector] | None = None,
    on_file_done: Callable[[FileInfo, int, int], None] | None = None,
) -> list[dict[str, Any]]:
    active_detectors = detectors or load_detectors()
    findings: list[dict[str, Any]] = []
    total = len(files_to_scan)
    for index, file_info in enumerate(files_to_scan, start=1):
        findings.extend(scan_file(file_info, active_detectors))
        if on_file_done:
            on_file_done(file_info, index, total)
    return findings


def _regex_findings(file_info: FileInfo, lines: list[str], detector: Detector) -> list[dict[str, Any]]:
    if not detector.regex:
        return []

    compiled = re.compile(detector.regex)
    validator = VALIDATORS.get(detector.validator or "")
    findings: list[dict[str, Any]] = []
    for line_number, line in enumerate(lines, start=1):
        for match in compiled.finditer(line):
            value = match.group(0)
            validator_confirmed = False
            if validator:
                validator_confirmed = validator(value)
                if not validator_confirmed:
                    continue
            if (
                detector.context_keywords
                and not validator_confirmed
                and not _has_context(lines, line_number, detector.context_keywords)
            ):
                continue

            findings.append(
                _finding(
                    file_info=file_info,
                    detector=detector,
                    match_type="value",
                    line=line_number,
                    column=match.start() + 1,
                    evidence=value,
                    validator_confirmed=validator_confirmed,
                )
            )
    return findings


def _field_name_findings(file_info: FileInfo, lines: list[str], detector: Detector) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    patterns = [_field_pattern(pattern) for pattern in detector.field_name_patterns]
    for line_number, line in enumerate(lines, start=1):
        for pattern in patterns:
            match = pattern.search(line)
            if not match:
                continue
            findings.append(
                _finding(
                    file_info=file_info,
                    detector=detector,
                    match_type="field_name",
                    line=line_number,
                    column=match.start() + 1,
                    evidence=match.group(0),
                    validator_confirmed=False,
                )
            )
            break
    return findings


def _finding(
    *,
    file_info: FileInfo,
    detector: Detector,
    match_type: str,
    line: int,
    column: int,
    evidence: str,
    validator_confirmed: bool,
) -> dict[str, Any]:
    return {
        "pii_type": detector.id,
        "category": detector.category,
        "match_type": match_type,
        "file_path": str(file_info.path),
        "relative_path": file_info.relative_path,
        "line": line,
        "column": column,
        "evidence": evidence,
        "evidence_preview": _preview(evidence),
        "validator_confirmed": validator_confirmed,
        "severity_base": detector.severity_base,
        "is_test_or_fixture": file_info.is_test_or_fixture,
        "flow": None,
        "sink": None,
    }


def _field_pattern(pattern: str) -> re.Pattern[str]:
    body = re.escape(pattern).replace("_", r"[_\- ]?")
    return re.compile(rf"(?<![A-Za-z0-9]){body}(?![A-Za-z0-9])", re.IGNORECASE)


def _has_context(lines: list[str], line_number: int, keywords: list[str]) -> bool:
    start = max(0, line_number - 2)
    end = min(len(lines), line_number + 1)
    window = "\n".join(lines[start:end]).lower()
    return any(keyword.lower() in window for keyword in keywords)


def _preview(value: str) -> str:
    if len(value) <= 4:
        return "*" * len(value)
    return f"{value[:2]}{'*' * min(len(value) - 4, 8)}{value[-2:]}"


def _deduplicate(findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[tuple[str, int, int, str, str]] = set()
    unique: list[dict[str, Any]] = []
    for finding in findings:
        key = (
            finding["relative_path"],
            finding["line"],
            finding["column"],
            finding["pii_type"],
            finding["match_type"],
        )
        if key in seen:
            continue
        seen.add(key)
        unique.append(finding)
    return unique
