"""Interface en ligne de commande."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from todoscan import __version__
from todoscan.scanner import DEFAULT_TAGS, scan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="todoscan",
        description="Liste les TODO, FIXME, HACK... présents dans un projet.",
    )
    parser.add_argument("path", nargs="?", default=".", help="fichier ou dossier (défaut : .)")
    parser.add_argument(
        "-t", "--tags", default=",".join(DEFAULT_TAGS),
        help="tags à chercher, séparés par des virgules",
    )
    parser.add_argument(
        "-e", "--exclude", action="append", default=[],
        help="nom de dossier à ignorer (répétable)",
    )
    parser.add_argument("-f", "--format", choices=("text", "json"), default="text")
    parser.add_argument(
        "--fail-on-found", action="store_true",
        help="code de sortie 1 si au moins un élément est trouvé (utile en CI)",
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.path)
    if not root.exists():
        print(f"todoscan: chemin introuvable : {root}", file=sys.stderr)
        return 2

    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    items = scan(root, tags=tags, exclude=args.exclude)

    if args.format == "json":
        print(json.dumps([i.to_dict() for i in items], indent=2, ensure_ascii=False))
    else:
        for item in items:
            print(f"{item.path}:{item.line}: [{item.tag}] {item.text}")
        counts = Counter(i.tag for i in items)
        summary = ", ".join(f"{n} {tag}" for tag, n in sorted(counts.items())) or "aucun"
        print(f"\n{len(items)} élément(s) trouvé(s) ({summary})", file=sys.stderr)

    return 1 if (args.fail_on_found and items) else 0
