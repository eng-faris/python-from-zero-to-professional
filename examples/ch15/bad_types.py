def format_cents(cents: int) -> str:
    return f"{cents // 100}.{cents % 100:02d}"


def total(amounts: list[int]) -> int:
    return sum(amounts)


print(format_cents("19.99"))
print(total([1, 2, "3"]))
count: int = total([1]) + "x"
