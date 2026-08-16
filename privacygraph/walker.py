from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


IGNORED_DIRS = {
    ".git",
    ".hg",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    "build",
    "dist",
    "node_modules",
    "venv",
    ".venv",
    "env",
}

TEST_PATH_MARKERS = {
    "test",
    "tests",
    "fixture",
    "fixtures",
    "mock",
    "mocks",
    "sample",
    "samples",
    "dummy",
    "fake",
}


@dataclass(frozen=True)
class FileInfo:
    path: Path
    relative_path: str
    language: str
    is_test_or_fixture: bool


def iter_python_files(repo: str | Path) -> list[FileInfo]:
    root = Path(repo).resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    files: list[FileInfo] = []
    for path in root.rglob("*.py"):
        if _is_ignored(path, root):
            continue

        rel = path.relative_to(root)
        files.append(
            FileInfo(
                path=path,
                relative_path=rel.as_posix(),
                language="python",
                is_test_or_fixture=_is_test_or_fixture(rel),
            )
        )
    return sorted(files, key=lambda item: item.relative_path)


def _is_ignored(path: Path, root: Path) -> bool:
    try:
        rel_parts = path.relative_to(root).parts
    except ValueError:
        return True
    return any(part in IGNORED_DIRS for part in rel_parts[:-1])


def _is_test_or_fixture(relative_path: Path) -> bool:
    parts = [part.lower() for part in relative_path.parts]
    stem = relative_path.stem.lower()
    return any(part in TEST_PATH_MARKERS for part in parts) or any(
        marker in stem for marker in TEST_PATH_MARKERS
    )
