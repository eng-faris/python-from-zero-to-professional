from datetime import date

from ledger.models import Category, Expense
from ledger.reports import totals_by_category


def test_totals_by_category() -> None:
    expenses = [
        Expense(date(2026, 12, 1), Category.FOOD, 1250),
        Expense(date(2026, 12, 2), Category.RENT, 80000),
        Expense(date(2026, 12, 3), Category.FOOD, 4999),
    ]
    assert totals_by_category(expenses) == {
        Category.FOOD: 6249,
        Category.RENT: 80000,
    }


def test_totals_of_nothing() -> None:
    assert totals_by_category([]) == {}
