def format_cents(cents: int) -> str:
    dollars, remainder = divmod(cents, 100)
    return f"{dollars}.{remainder:02d}"


def add_tax(cents: int, rate_percent: int = 15) -> int:
    return cents + cents * rate_percent // 100


print(format_cents(1999))
print(format_cents(5))
print(add_tax(1000))
print(add_tax(1000, rate_percent=5))
print(add_tax(rate_percent=10, cents=2000))
