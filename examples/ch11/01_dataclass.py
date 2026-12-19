from dataclasses import dataclass


@dataclass
class Expense:
    date: str
    category: str
    cents: int


a = Expense("2026-12-01", "food", 1250)
print(a)
print(a == Expense("2026-12-01", "food", 1250))
a.cents = 1300
print(a)
