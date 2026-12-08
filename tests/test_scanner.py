from pathlib import Path

from todoscan.cli import main
from todoscan.scanner import scan


def make_project(tmp_path: Path) -> Path:
    (tmp_path / "a.py").write_text("x = 1  # TODO: refactor\nprint('ok')\n# FIXME(bob) crash\n")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "lib.js").write_text("// TODO ignored\n")
    (tmp_path / "bin.dat").write_bytes(b"\xff\xfe\x00TODO")
    return tmp_path


def test_finds_items_and_ignores_default_dirs(tmp_path):
    items = scan(make_project(tmp_path))
    assert [(i.path, i.line, i.tag) for i in items] == [("a.py", 1, "TODO"), ("a.py", 3, "FIXME")]
    assert items[0].text == "refactor"
    assert items[1].text == "crash"


def test_custom_tags(tmp_path):
    items = scan(make_project(tmp_path), tags=["FIXME"])
    assert len(items) == 1


def test_exclude(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "n.md").write_text("<!-- TODO: write docs -->\n")
    assert len(scan(tmp_path, exclude=["docs"])) == 0


def test_cli_fail_on_found(tmp_path, capsys):
    make_project(tmp_path)
    assert main([str(tmp_path)]) == 0
    assert main([str(tmp_path), "--fail-on-found"]) == 1
    assert main([str(tmp_path / "nope")]) == 2


def test_cli_json(tmp_path, capsys):
    make_project(tmp_path)
    main([str(tmp_path), "-f", "json"])
    assert '"tag": "TODO"' in capsys.readouterr().out
