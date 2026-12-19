class Expense:
    def __init__(self, date: str, category: str, cents: int) -> None:
        self.date = date
        self.category = category
        self.cents = cents

    def label(self) -> str:
        return f"{self.date} {self.category}"


first = Expense("2026-12-01", "food", 1250)
print(first.label())
print(first.cents)
print(first)
print(first == Expense("2026-12-01", "food", 1250))
