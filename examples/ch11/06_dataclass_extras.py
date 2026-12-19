from dataclasses import asdict, dataclass, field, replace
from enum import StrEnum


@dataclass(order=True)
class Item:
    cents: int
    name: str = field(compare=False, default="")
    tags: list[str] = field(default_factory=list, compare=False)

    def __post_init__(self):
        if self.cents < 0:
            raise ValueError("cents must not be negative")


first = Item(500, "tea")
second = replace(first, cents=900)
print(first)
print(second, first < second)
print(asdict(second))

try:
    Item(-1)
except ValueError as error:
    print("ValueError:", error)


class Category(StrEnum):
    FOOD = "food"
    RENT = "rent"


print(list(Category))
print(Category("food") is Category.FOOD, Category.FOOD == "food", Category.FOOD.name)
try:
    Category("fun")
except ValueError as error:
    print("ValueError:", error)
