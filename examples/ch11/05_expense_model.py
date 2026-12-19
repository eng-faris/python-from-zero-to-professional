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
    def from_line(cls, line: str) -> "Expense":
        day_text, category_text, cents_text = line.strip().split(",")
        return cls(date.fromisoformat(day_text), Category(category_text), int(cents_text))


lines = ["2026-12-03,food,4999", "2026-12-01,rent,80000", "2026-12-02,travel,15000"]
expenses = [Expense.from_line(line) for line in lines]
for expense in sorted(expenses, key=lambda e: e.day):
    print(expense.day, expense.category, expense.cents)
print(expenses[0])

try:
    Expense.from_line("2026-12-04,fun,100")
except ValueError as error:
    print("ValueError:", error)
