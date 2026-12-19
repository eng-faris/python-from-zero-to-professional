from enum import StrEnum


class Category(StrEnum):
    FOOD = "food"
    RENT = "rent"
    TRAVEL = "travel"


print(Category.FOOD)
print(Category("rent"))
print(Category.FOOD == "food")
print([c.value for c in Category])

try:
    Category("fun")
except ValueError as error:
    print("ValueError:", error)
