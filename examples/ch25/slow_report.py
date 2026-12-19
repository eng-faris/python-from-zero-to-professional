from datetime import date

from ledger.models import Category, Expense


def make_expenses(count):
    categories = list(Category)
    return [
        Expense(date(2026, 1, 1), categories[number % 3], number % 1000)
        for number in range(count)
    ]


def slow_totals(expenses):
    totals = {}
    for category in Category:
        totals[category] = sum(e.cents for e in expenses if e.category == category)
    return totals


def fast_totals(expenses):
    totals = {category: 0 for category in Category}
    for expense in expenses:
        totals[expense.category] += expense.cents
    return totals


if __name__ == "__main__":
    expenses = make_expenses(60000)
    assert slow_totals(expenses) == fast_totals(expenses)
    print(fast_totals(expenses))
