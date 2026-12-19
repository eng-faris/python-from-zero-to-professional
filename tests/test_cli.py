from pathlib import Path

import pytest

from ledger.cli import main


def run(args: list[str], capsys: pytest.CaptureFixture[str]) -> tuple[int, str, str]:
    code = main(args)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_add_then_list(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    db = str(tmp_path / "ledger.db")
    code, _, _ = run(
        ["--db", db, "add", "food", "12.50", "--date", "2026-12-01"], capsys
    )
    assert code == 0
    code, out, _ = run(["--db", db, "list"], capsys)
    assert code == 0
    assert "2026-12-01" in out
    assert "12.50" in out


def test_invalid_amount(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    db = str(tmp_path / "ledger.db")
    code, out, err = run(["--db", db, "add", "food", "abc"], capsys)
    assert code == 2
    assert out == ""
    assert "error:" in err


def test_summary(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    db = str(tmp_path / "ledger.db")
    run(["--db", db, "add", "food", "12.50", "--date", "2026-12-01"], capsys)
    run(["--db", db, "add", "food", "49.99", "--date", "2026-12-03"], capsys)
    run(["--db", db, "add", "rent", "800", "--date", "2026-12-02"], capsys)
    code, out, _ = run(["--db", db, "summary"], capsys)
    assert code == 0
    assert "62.49" in out
    assert "862.49" in out


def test_import_text_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    source = tmp_path / "old.txt"
    source.write_text("2026-12-01,food,1250\n2026-12-02,rent,80000\n", encoding="utf-8")
    db = str(tmp_path / "ledger.db")
    code, out, _ = run(["--db", db, "import", str(source)], capsys)
    assert code == 0
    assert "imported 2 expenses" in out


def test_unknown_category_exits(tmp_path: Path) -> None:
    with pytest.raises(SystemExit) as info:
        main(["--db", str(tmp_path / "x.db"), "add", "fun", "5"])
    assert info.value.code == 2
