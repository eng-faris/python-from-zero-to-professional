expense = {"date": "2026-12-01", "category": "food", "cents": 1250}
print(expense["category"])
print(expense.get("note", "no note"))
expense["note"] = "lunch"
for key, value in expense.items():
    print(key, "=", value)

counts = {}
for category in ["food", "rent", "food"]:
    counts[category] = counts.get(category, 0) + 1
print(counts)
