from dataclasses import FrozenInstanceError, asdict, dataclass, replace


@dataclass(frozen=True, slots=True)
class Expense:
    date: str
    category: str
    cents: int


e = Expense("2026-12-01", "food", 1250)
try:
    e.cents = 1
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)

print(replace(e, cents=2000))
print(asdict(e))
print(hash(e) == hash(Expense("2026-12-01", "food", 1250)))
