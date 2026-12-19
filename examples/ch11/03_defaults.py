from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Receipt:
    store: str
    items: list[int] = field(default_factory=list)


r1 = Receipt(store="A")
r2 = Receipt(store="B")
r1.items.append(100)
print(r1)
print(r2)

try:
    Receipt("A")
except TypeError as error:
    print("TypeError:", error)

try:

    @dataclass
    class Bad:
        items: list[int] = []

except ValueError as error:
    print("ValueError:", error)
