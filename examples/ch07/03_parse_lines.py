from pathlib import Path

file = Path("work/ch07/expenses.txt")
total = 0
with file.open(encoding="utf-8") as handle:
    for line in handle:
        date, category, cents = line.strip().split(",")
        total += int(cents)
        print(date, category, int(cents))
print("total", total)
