"""The core data model for Ledger."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum


class Category(StrEnum):
    FOOD = "food"
    RENT = "rent"
    TRAVEL = "travel"


@dataclass(frozen=True, slots=True)
class Expense:
    day: date
    category: Category
    cents: int

    @classmethod
    def from_line(cls, line: str) -> Expense:
        day_text, category_text, cents_text = line.strip().split(",")
        return cls(
            date.fromisoformat(day_text), Category(category_text), int(cents_text)
        )

    def to_line(self) -> str:
        return f"{self.day.isoformat()},{self.category.value},{self.cents}"
