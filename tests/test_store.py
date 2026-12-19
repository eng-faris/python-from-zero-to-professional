from datetime import date
from pathlib import Path

from ledger.models import Category, Expense
from ledger.store import FileStore


def test_missing_file_is_empty(tmp_path: Path) -> None:
    assert FileStore(tmp_path / "none.txt").all() == []


def test_add_then_all(tmp_path: Path) -> None:
    store = FileStore(tmp_path / "data" / "expenses.txt")
    first = Expense(date(2026, 12, 1), Category.FOOD, 1250)
    second = Expense(date(2026, 12, 2), Category.RENT, 80000)
    store.add(first)
    store.add(second)
    assert store.all() == [first, second]
