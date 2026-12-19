def first_cents(values: list[int]) -> int | None:
    if not values:
        return None
    return values[0]


result = first_cents([5])
print(result + 1)

if result is not None:
    print(result + 1)


def total(values: list[int]) -> int:
    return sum(values)


total(["a", "b"])
