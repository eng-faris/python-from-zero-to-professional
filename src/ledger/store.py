"""Keep expenses in a plain text file, one per line."""

from pathlib import Path

from ledger.models import Expense


class FileStore:
    def __init__(self, path: Path) -> None:
        self._path = path

    def all(self) -> list[Expense]:
        if not self._path.exists():
            return []
        text = self._path.read_text(encoding="utf-8")
        return [Expense.from_line(line) for line in text.splitlines() if line.strip()]

    def add(self, expense: Expense) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with self._path.open("a", encoding="utf-8") as handle:
            handle.write(expense.to_line() + "\n")
