from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Callable

from privacygraph.detectors.regex_engine import load_detectors, scan_files_iter
from privacygraph.risk_scorer import apply_scores
from privacygraph.walker import FileInfo, iter_python_files


ProgressCallback = Callable[[str, dict[str, Any]], None]
SEMGREP_TIMEOUT_SECONDS = 45


SANITIZER_RE = re.compile(r"(hashlib\.|encrypt|mask|redact|anonymize)", re.IGNORECASE)
ASSIGNMENT_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=")
NAME_RE = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*\b")
SINK_RE = re.compile(
    r"\b(?:logger|logging)\.(?:debug|info|warning|warn|error|exception|critical)\s*\("
    r"|\bprint\s*\("
    r"|\brequests\.(?:post|get)\s*\("
    r"|\bhttpx\.[A-Za-z_][A-Za-z0-9_]*\s*\("
    r"|\bsentry_sdk\.[A-Za-z_][A-Za-z0-9_]*\s*\("
    r"|(?:\.post|\.send)\s*\("
    # Database / ORM sinks
    r"|\.execute\s*\("
    r"|\.executemany\s*\("
    r"|\.commit\s*\("
    r"|\.save\s*\("
    r"|\.insert\s*\("
    r"|\.update\s*\("
    r"|\.create\s*\("
    # Streamlit display sinks
    r"|\bst\.write\s*\("
    r"|\bst\.dataframe\s*\("
    r"|\bst\.text\s*\("
    r"|\bst\.markdown\s*\("
    r"|\bst\.json\s*\("
)


def scan_repo(
    repo: str | Path,
    run_semgrep: bool = True,
    suppress_fixtures: bool = True,
    progress: ProgressCallback | None = None,
) -> dict[str, Any]:
    root = Path(repo).resolve()
    _emit(progress, "discover_start", {"repo": str(root)})
    files = iter_python_files(root)
    _emit(progress, "discover_done", {"files": len(files)})

    _emit(progress, "detectors_start", {})
    detectors = load_detectors()
    _emit(progress, "detectors_done", {"detectors": len(detectors)})

    _emit(progress, "regex_start", {"files": len(files)})
    regex_findings = scan_files_iter(
        files,
        detectors,
        on_file_done=lambda file_info, index, total: _emit(
            progress,
            "regex_file_done",
            {"file": file_info.relative_path, "index": index, "total": total},
        ),
    )
    _emit(progress, "regex_done", {"findings": len(regex_findings)})

    _emit(progress, "flow_start", {"files": len(files)})
    flow_findings = _fallback_flow_findings(files, regex_findings, progress)
    _emit(progress, "flow_done", {"findings": len(flow_findings)})

    semgrep_available = shutil.which("semgrep") is not None
    semgrep_result: dict[str, Any] = {
        "available": semgrep_available,
        "executable": shutil.which("semgrep"),
        "status": "skipped",
        "exit_code": None,
        "stderr": "",
        "error": "",
        "findings": [],
    }
    if not run_semgrep:
        semgrep_result["status"] = "disabled"
        _emit(progress, "semgrep_skipped", {"reason": "disabled"})
    elif not files:
        semgrep_result["status"] = "skipped_no_python"
        _emit(progress, "semgrep_skipped", {"reason": "no_python_files"})
    elif not semgrep_available:
        semgrep_result["status"] = "not_found"
        _emit(progress, "semgrep_skipped", {"reason": "not_found"})
    else:
        _emit(progress, "semgrep_start", {"files": len(files)})
        semgrep_result = _run_semgrep(root, progress, len(files))
        _emit(
            progress,
            "semgrep_done",
            {
                "findings": len(semgrep_result["findings"]),
                "exit_code": semgrep_result["exit_code"],
                "status": semgrep_result["status"],
            },
        )

    _emit(progress, "score_start", {})
    findings = apply_scores(
        _merge_findings(regex_findings, flow_findings),
        suppress_fixtures=suppress_fixtures,
    )
    _emit(progress, "score_done", {"findings": len(findings)})
    return {
        "repo": str(root),
        "files_scanned": len(files),
        "findings": findings,
        "semgrep": semgrep_result,
    }


def _fallback_flow_findings(
    files: list[FileInfo],
    findings: list[dict[str, Any]],
    progress: ProgressCallback | None = None,
) -> list[dict[str, Any]]:
    by_path: dict[str, list[dict[str, Any]]] = {}
    for finding in findings:
        by_path.setdefault(finding["file_path"], []).append(finding)

    flow_findings: list[dict[str, Any]] = []
    total = len(files)
    for index, file_info in enumerate(files, start=1):
        file_findings = by_path.get(str(file_info.path), [])
        if not file_findings:
            _emit(
                progress,
                "flow_file_done",
                {"file": file_info.relative_path, "index": index, "total": total},
            )
            continue
        lines = file_info.path.read_text(encoding="utf-8", errors="ignore").splitlines()
        tainted: dict[str, dict[str, Any]] = {}
        for line_number, line in enumerate(lines, start=1):
            line_findings = [item for item in file_findings if item["line"] == line_number]
            if SANITIZER_RE.search(line):
                continue

            assignment = ASSIGNMENT_RE.search(line)
            if assignment and line_findings:
                tainted[assignment.group(1)] = _best_source(line_findings)
            elif assignment:
                for name in NAME_RE.findall(line):
                    if name in tainted:
                        tainted[assignment.group(1)] = tainted[name]
                        break

            if not _is_sink(line):
                continue

            for source in _sources_for_sink(line, line_findings, tainted):
                flowed = dict(source)
                flowed["flow"] = {
                    "source": f"{source['relative_path']}:{source['line']}",
                    "sink": f"{file_info.relative_path}:{line_number}",
                }
                flowed["sink"] = {
                    "line": line_number,
                    "code": line.strip(),
                }
                flow_findings.append(flowed)
        _emit(
            progress,
            "flow_file_done",
            {"file": file_info.relative_path, "index": index, "total": total},
        )
    return flow_findings


def _emit(progress: ProgressCallback | None, event: str, payload: dict[str, Any]) -> None:
    if progress:
        progress(event, payload)


def _run_semgrep(
    root: Path,
    progress: ProgressCallback | None = None,
    file_count: int = 0,
) -> dict[str, Any]:
    executable = shutil.which("semgrep")
    result: dict[str, Any] = {
        "available": executable is not None,
        "executable": executable,
        "status": "not_found" if executable is None else "completed",
        "exit_code": None,
        "stderr": "",
        "error": "",
        "findings": [],
    }
    if executable is None:
        return result

    config = Path(__file__).resolve().parent / "rules" / "taint_rules.yaml"
    command = [
        executable or "semgrep",
        "--config",
        str(config),
        "--json",
        "--metrics",
        "off",
        "--include",
        "*.py",
        "--exclude",
        ".git",
        "--exclude",
        "node_modules",
        "--exclude",
        "venv",
        "--exclude",
        ".venv",
        "--exclude",
        "build",
        str(root),
    ]
    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "SEMGREP_SEND_METRICS": "off"},
        )
    except OSError as exc:
        result["status"] = "failed"
        result["error"] = str(exc)
        return result

    started_at = time.monotonic()
    stdout = ""
    stderr = ""
    try:
        while True:
            try:
                stdout, stderr = process.communicate(timeout=5)
                break
            except subprocess.TimeoutExpired:
                elapsed = int(time.monotonic() - started_at)
                _emit(
                    progress,
                    "semgrep_progress",
                    {
                        "elapsed": elapsed,
                        "files": file_count,
                    },
                )
                if elapsed >= SEMGREP_TIMEOUT_SECONDS:
                    process.kill()
                    stdout, stderr = process.communicate()
                    result["status"] = "timeout"
                    result["exit_code"] = process.returncode
                    result["stderr"] = (stderr or "").strip()
                    result["error"] = (
                        f"Semgrep exceeded {SEMGREP_TIMEOUT_SECONDS} seconds and was stopped."
                    )
                    return result
    except subprocess.SubprocessError:
        process.kill()
        result["status"] = "failed"
        result["error"] = "Semgrep subprocess failed."
        return result

    result["exit_code"] = process.returncode
    result["stderr"] = (stderr or "").strip()
    if process.returncode not in (0, 1):
        result["status"] = "failed"
    if not stdout:
        return result
    try:
        payload = json.loads(stdout)
    except json.JSONDecodeError:
        result["status"] = "failed"
        result["error"] = "Semgrep did not return valid JSON."
        return result
    results = payload.get("results", [])
    result["findings"] = [
        {
            "rule_id": item.get("check_id"),
            "path": item.get("path"),
            "line": item.get("start", {}).get("line"),
            "message": item.get("extra", {}).get("message"),
        }
        for item in results
    ]
    return result


def _merge_findings(
    regex_findings: list[dict[str, Any]], flow_findings: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Merge regex and flow findings, preserving the higher-quality base finding.

    When a flow finding matches an existing regex finding on the same
    (path, line, pii_type, match_type) key, the flow/sink metadata is
    copied onto the regex finding rather than replacing it.  This prevents
    a flow finding from silently dropping ``validator_confirmed=True``.
    """
    keyed: dict[tuple[str, int, str, str], dict[str, Any]] = {}
    for finding in regex_findings:
        key = (
            finding["relative_path"],
            finding["line"],
            finding["pii_type"],
            finding["match_type"],
        )
        keyed[key] = finding

    for finding in flow_findings:
        key = (
            finding["relative_path"],
            finding["line"],
            finding["pii_type"],
            finding["match_type"],
        )
        if key in keyed:
            # Enhance the existing regex finding with flow data, don't replace it.
            keyed[key]["flow"] = finding.get("flow")
            keyed[key]["sink"] = finding.get("sink")
        else:
            keyed[key] = finding

    return list(keyed.values())


def _best_source(findings: list[dict[str, Any]]) -> dict[str, Any]:
    return sorted(
        findings,
        key=lambda item: (
            item["match_type"] != "value",
            not item["validator_confirmed"],
            item["pii_type"],
        ),
    )[0]


def _sources_for_sink(
    line: str, line_findings: list[dict[str, Any]], tainted: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    sources: list[dict[str, Any]] = []
    for name in NAME_RE.findall(line):
        if name in tainted:
            sources.append(tainted[name])
    sources.extend(line_findings)
    return _unique_sources(sources)


def _is_sink(line: str) -> bool:
    return SINK_RE.search(line) is not None


def _unique_sources(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[tuple[str, int, str, str]] = set()
    unique: list[dict[str, Any]] = []
    for source in sources:
        key = (
            source["relative_path"],
            source["line"],
            source["pii_type"],
            source["match_type"],
        )
        if key in seen:
            continue
        seen.add(key)
        unique.append(source)
    return unique
