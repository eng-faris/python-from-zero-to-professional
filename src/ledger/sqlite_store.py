"""Keep expenses in a SQLite database."""

import sqlite3
from collections.abc import Iterable
from contextlib import closing
from datetime import date
from pathlib import Path

from ledger.models import Category, Expense

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY,
    day TEXT NOT NULL,
    category TEXT NOT NULL,
    cents INTEGER NOT NULL CHECK (cents >= 0)
)
"""


class SqliteStore:
    def __init__(self, path: Path) -> None:
        self._path = path
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._connect()) as connection, connection:
            connection.execute(SCHEMA)

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._path)

    def add(self, expense: Expense) -> None:
        self.add_many([expense])

    def add_many(self, expenses: Iterable[Expense]) -> int:
        rows = [(e.day.isoformat(), e.category.value, e.cents) for e in expenses]
        with closing(self._connect()) as connection, connection:
            connection.executemany(
                "INSERT INTO expenses (day, category, cents) VALUES (?, ?, ?)", rows
            )
        return len(rows)

    def all(self) -> list[Expense]:
        query = "SELECT day, category, cents FROM expenses ORDER BY day, id"
        with closing(self._connect()) as connection:
            rows = connection.execute(query).fetchall()
        return [
            Expense(date.fromisoformat(day), Category(category), cents)
            for day, category, cents in rows
        ]
