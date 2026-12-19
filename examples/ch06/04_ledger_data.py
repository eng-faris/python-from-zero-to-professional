expenses = [
    {"date": "2026-12-01", "category": "food", "cents": 1250},
    {"date": "2026-12-02", "category": "rent", "cents": 80000},
    {"date": "2026-12-03", "category": "food", "cents": 4999},
    {"date": "2026-12-04", "category": "travel", "cents": 15000},
]

totals = {}
for expense in expenses:
    category = expense["category"]
    totals[category] = totals.get(category, 0) + expense["cents"]

for category, cents in sorted(totals.items(), key=lambda item: item[1], reverse=True):
    print(f"{category:<8} {cents // 100}.{cents % 100:02d}")

biggest = max(expenses, key=lambda expense: expense["cents"])
print("Biggest:", biggest["date"], biggest["category"])
