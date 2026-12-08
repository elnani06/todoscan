"""Logique de scan : parcours des fichiers et détection des tags."""

from __future__ import annotations

import re
from collections.abc import Iterable, Iterator
from dataclasses import asdict, dataclass
from pathlib import Path

DEFAULT_TAGS = ("TODO", "FIXME", "HACK", "XXX", "BUG")
DEFAULT_IGNORED_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv",
    "dist", "build", ".tox", ".mypy_cache", ".ruff_cache", ".pytest_cache",
}
MAX_FILE_SIZE = 1_000_000  # 1 Mo


@dataclass(frozen=True)
class Item:
    path: str
    line: int
    tag: str
    text: str

    def to_dict(self) -> dict:
        return asdict(self)


def build_pattern(tags: Iterable[str]) -> re.Pattern[str]:
    names = "|".join(re.escape(t.upper()) for t in tags)
    # Le tag doit suivre un marqueur de commentaire (#, //, /*, <!--, --, ;)
    return re.compile(rf"(?:#|//|/\*|<!--|--|;)\s*({names})\b\s*(?:\([^)]*\))?\s*[:\-]?\s*(.*)")


def scan_file(path: Path, pattern: re.Pattern[str], root: Path | None = None) -> list[Item]:
    """Retourne les éléments trouvés dans un fichier (liste vide si binaire/illisible)."""
    try:
        if path.stat().st_size > MAX_FILE_SIZE:
            return []
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []

    display = str(path.relative_to(root)) if root else str(path)
    items = []
    for number, line in enumerate(content.splitlines(), start=1):
        match = pattern.search(line)
        if match:
            items.append(Item(display, number, match.group(1), match.group(2).strip()))
    return items


def iter_files(root: Path, ignored_dirs: set[str]) -> Iterator[Path]:
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if any(part in ignored_dirs for part in path.relative_to(root).parts):
            continue
        if path.is_file():
            yield path


def scan(
    root: Path,
    tags: Iterable[str] = DEFAULT_TAGS,
    exclude: Iterable[str] = (),
) -> list[Item]:
    """Scanne un fichier ou un dossier et retourne tous les éléments trouvés."""
    pattern = build_pattern(tags)
    ignored = DEFAULT_IGNORED_DIRS | set(exclude)
    base = root if root.is_dir() else root.parent
    items: list[Item] = []
    for file in iter_files(root, ignored):
        items.extend(scan_file(file, pattern, base))
    return items
