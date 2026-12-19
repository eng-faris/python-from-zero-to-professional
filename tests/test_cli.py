from pathlib import Path

import pytest

from ledger.cli import main


def run(args: list[str], capsys: pytest.CaptureFixture[str]) -> tuple[int, str, str]:
    code = main(args)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def test_add_then_list(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    file = str(tmp_path / "expenses.txt")
    code, _, _ = run(
        ["--file", file, "add", "food", "12.50", "--date", "2026-12-01"], capsys
    )
    assert code == 0
    code, out, _ = run(["--file", file, "list"], capsys)
    assert code == 0
    assert "2026-12-01" in out
    assert "12.50" in out


def test_invalid_amount(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    file = str(tmp_path / "expenses.txt")
    code, out, err = run(["--file", file, "add", "food", "abc"], capsys)
    assert code == 2
    assert out == ""
    assert "error:" in err


def test_summary(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    file = str(tmp_path / "expenses.txt")
    run(["--file", file, "add", "food", "12.50", "--date", "2026-12-01"], capsys)
    run(["--file", file, "add", "food", "49.99", "--date", "2026-12-03"], capsys)
    run(["--file", file, "add", "rent", "800", "--date", "2026-12-02"], capsys)
    code, out, _ = run(["--file", file, "summary"], capsys)
    assert code == 0
    assert "62.49" in out
    assert "862.49" in out


def test_unknown_category_exits(tmp_path: Path) -> None:
    with pytest.raises(SystemExit) as info:
        main(["--file", str(tmp_path / "x.txt"), "add", "fun", "5"])
    assert info.value.code == 2
