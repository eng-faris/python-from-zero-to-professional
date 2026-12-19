"""Summaries over a collection of expenses."""

from collections import defaultdict
from collections.abc import Iterable

from ledger.models import Category, Expense


def totals_by_category(expenses: Iterable[Expense]) -> dict[Category, int]:
    """Add up the cents spent in each category."""
    totals: defaultdict[Category, int] = defaultdict(int)
    for expense in expenses:
        totals[expense.category] += expense.cents
    return dict(totals)
