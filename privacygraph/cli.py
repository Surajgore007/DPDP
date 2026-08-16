from __future__ import annotations

from pathlib import Path
from typing import Any

import click

from privacygraph.report import write_markdown_report
from privacygraph.scanner import scan_repo


@click.group()
def cli() -> None:
    """PrivacyGraph local PII scanner."""


@cli.command()
@click.option("--repo", "repo_path", required=True, type=click.Path(exists=True, file_okay=False))
@click.option(
    "--output",
    "output_path",
    type=click.Path(dir_okay=False),
    default="privacygraph-report.md",
    show_default=True,
)
@click.option("--no-semgrep", is_flag=True, help="Skip Semgrep execution.")
@click.option(
    "--no-fixture-suppression",
    is_flag=True,
    help="Disable test/fixture severity downgrade (show true severity).",
)
def scan(repo_path: str, output_path: str, no_semgrep: bool, no_fixture_suppression: bool) -> None:
    """Scan a local Python codebase and write a Markdown report."""
    reporter = _ScanProgressReporter()
    try:
        result = scan_repo(
            Path(repo_path),
            run_semgrep=not no_semgrep,
            suppress_fixtures=not no_fixture_suppression,
            progress=reporter,
        )
    finally:
        reporter.close()

    click.echo("Writing Markdown report...")
    report_path = write_markdown_report(result, output_path)
    click.echo("Report write complete.")
    click.echo("")
    click.echo(f"Scanned {result['files_scanned']} Python files")
    if result["files_scanned"] == 0:
        click.echo("No Python files found. Phase 1 scans Python code only and ignores node_modules/venv/build paths.")
    click.echo(f"Findings: {len(result['findings'])}")
    click.echo(f"Report written to {report_path}")
    if result["semgrep"]["status"] == "not_found":
        click.echo("Semgrep not found; used deterministic local detection and fallback flow checks.")
    elif result["semgrep"]["status"] == "disabled":
        click.echo("Semgrep skipped because --no-semgrep was provided.")
    elif result["semgrep"]["status"] == "failed":
        click.echo(f"Semgrep failed: {result['semgrep'].get('error') or result['semgrep'].get('stderr')}")
    elif result["semgrep"]["status"] == "timeout":
        click.echo(result["semgrep"].get("error", "Semgrep timed out."))


class _ScanProgressReporter:
    def __init__(self) -> None:
        self._active_phase: str | None = None

    def __call__(self, event: str, payload: dict[str, Any]) -> None:
        if event == "discover_start":
            click.echo(f"Discovering Python files in {payload['repo']}...")
        elif event == "discover_done":
            click.echo(f"Discovered {payload['files']} Python files.")
        elif event == "detectors_start":
            click.echo("Loading detector definitions...")
        elif event == "detectors_done":
            click.echo(f"Loaded {payload['detectors']} detectors.")
        elif event == "regex_start":
            self._start_phase("Running regex and field-name detectors", payload["files"])
        elif event == "regex_file_done":
            self._file_progress("Scanning", payload)
        elif event == "regex_done":
            self._finish_phase()
            click.echo(f"Regex detection complete: {payload['findings']} raw findings.")
        elif event == "flow_start":
            self._start_phase("Tracing local PII flows", payload["files"])
        elif event == "flow_file_done":
            self._file_progress("Tracing", payload)
        elif event == "flow_done":
            self._finish_phase()
            click.echo(f"Flow analysis complete: {payload['findings']} flow findings.")
        elif event == "semgrep_start":
            click.echo(f"Running Semgrep taint rules across {payload['files']} Python files...")
            click.echo("Semgrep does not expose per-file progress; waiting for its JSON result.")
        elif event == "semgrep_progress":
            click.echo(
                f"Semgrep still running: {payload['elapsed']}s elapsed "
                f"({payload['files']} Python files in scope)."
            )
        elif event == "semgrep_done":
            if payload.get("status") == "failed":
                click.echo(f"Semgrep failed with exit code {payload['exit_code']}.")
            elif payload.get("status") == "timeout":
                click.echo(f"Semgrep timed out with exit code {payload['exit_code']}.")
            else:
                click.echo(
                    f"Semgrep complete: {payload['findings']} findings "
                    f"(exit code {payload['exit_code']})."
                )
        elif event == "semgrep_skipped":
            reason = payload["reason"]
            if reason == "no_python_files":
                click.echo("Skipping Semgrep: no Python files were discovered.")
            elif reason == "not_found":
                click.echo("Skipping Semgrep: semgrep executable was not found.")
            elif reason == "disabled":
                click.echo("Skipping Semgrep: disabled by --no-semgrep.")
        elif event == "score_start":
            click.echo("Scoring and prioritizing findings...")
        elif event == "score_done":
            click.echo(f"Scoring complete: {payload['findings']} prioritized findings.")

    def close(self) -> None:
        self._finish_phase()

    def _start_phase(self, label: str, total: int) -> None:
        self._finish_phase()
        if total <= 0:
            click.echo(f"{label}: no files to scan.")
            return
        self._active_phase = label
        click.echo(f"{label}: {total} files")

    def _file_progress(self, verb: str, payload: dict[str, Any]) -> None:
        if self._active_phase is None:
            return
        index = int(payload["index"])
        total = int(payload["total"])
        percent = int(index * 100 / total) if total else 100
        click.echo(f"  [{index}/{total} {percent:3d}%] {verb}: {payload['file']}")

    def _finish_phase(self) -> None:
        if self._active_phase is None:
            return
        self._active_phase = None


if __name__ == "__main__":
    cli()
