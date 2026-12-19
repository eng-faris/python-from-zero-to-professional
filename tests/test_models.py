from datetime import date

import pytest

from ledger.models import Category, Expense


def test_from_line() -> None:
    expense = Expense.from_line("2026-12-01,food,1250")
    assert expense == Expense(date(2026, 12, 1), Category.FOOD, 1250)


def test_round_trip(sample_line: str) -> None:
    assert Expense.from_line(sample_line).to_line() == sample_line


def test_unknown_category() -> None:
    with pytest.raises(ValueError):
        Expense.from_line("2026-12-01,fun,100")


def test_file_round_trip(tmp_path) -> None:
    path = tmp_path / "expenses.txt"
    lines = ["2026-12-01,food,1250", "2026-12-02,rent,80000"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    loaded = [
        Expense.from_line(line)
        for line in path.read_text(encoding="utf-8").splitlines()
    ]
    assert [expense.to_line() for expense in loaded] == lines
