from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Protocol

from ledger.models import Category, Expense
from ledger.sqlite_store import SqliteStore
from ledger.store import FileStore


class Store(Protocol):
    def add(self, expense: Expense) -> None: ...

    def all(self) -> list[Expense]: ...


class MemoryStore:
    def __init__(self) -> None:
        self._items: list[Expense] = []

    def add(self, expense: Expense) -> None:
        self._items.append(expense)

    def all(self) -> list[Expense]:
        return list(self._items)


def total_cents(store: Store) -> int:
    return sum(expense.cents for expense in store.all())


expense = Expense(date(2026, 12, 1), Category.FOOD, 1250)

with TemporaryDirectory() as folder:
    stores: list[Store] = [
        MemoryStore(),
        FileStore(Path(folder) / "a.txt"),
        SqliteStore(Path(folder) / "a.db"),
    ]
    for store in stores:
        store.add(expense)
        store.add(expense)
        print(type(store).__name__, total_cents(store))
