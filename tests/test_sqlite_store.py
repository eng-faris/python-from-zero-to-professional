import sqlite3
from datetime import date
from pathlib import Path

import pytest

from ledger.models import Category, Expense
from ledger.sqlite_store import SqliteStore


def test_empty_database(tmp_path: Path) -> None:
    assert SqliteStore(tmp_path / "ledger.db").all() == []


def test_add_then_all_is_sorted_by_day(tmp_path: Path) -> None:
    store = SqliteStore(tmp_path / "ledger.db")
    later = Expense(date(2026, 12, 5), Category.RENT, 80000)
    earlier = Expense(date(2026, 12, 1), Category.FOOD, 1250)
    store.add(later)
    store.add(earlier)
    assert store.all() == [earlier, later]


def test_data_survives_a_new_store_object(tmp_path: Path) -> None:
    path = tmp_path / "ledger.db"
    expense = Expense(date(2026, 12, 1), Category.TRAVEL, 15000)
    SqliteStore(path).add(expense)
    assert SqliteStore(path).all() == [expense]


def test_negative_amount_is_rejected_by_the_database(tmp_path: Path) -> None:
    store = SqliteStore(tmp_path / "ledger.db")
    with pytest.raises(sqlite3.IntegrityError):
        store.add(Expense(date(2026, 12, 1), Category.FOOD, -1))
