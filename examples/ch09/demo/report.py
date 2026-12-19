from demo.money import format_cents

print("report.py: __name__ is", __name__)


def total_line(label: str, cents: int) -> str:
    return f"{label}: {format_cents(cents)}"


def main() -> None:
    print(total_line("Food", 6249))
    print(total_line("Rent", 80000))


if __name__ == "__main__":
    main()
