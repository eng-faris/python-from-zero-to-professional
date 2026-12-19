for category in ("food", "rent", "travel", "groceries"):
    match category:
        case "food" | "groceries":
            group = "Food"
        case "rent":
            group = "Housing"
        case _:
            group = "Other"
    print(category, "->", group)
