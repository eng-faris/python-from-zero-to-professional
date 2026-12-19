"""Summaries and exports over a collection of expenses."""

import csv
import io
import json
from collections import defaultdict
from collections.abc import Iterable

from ledger.models import Category, Expense
from ledger.money import format_cents


def totals_by_category(expenses: Iterable[Expense]) -> dict[Category, int]:
    """Add up the cents spent in each category."""
    totals: defaultdict[Category, int] = defaultdict(int)
    for expense in expenses:
        totals[expense.category] += expense.cents
    return dict(totals)


def to_csv(expenses: Iterable[Expense]) -> str:
    """Write expenses as CSV text with a header row."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["date", "category", "cents", "amount"])
    for expense in expenses:
        writer.writerow(
            [
                expense.day.isoformat(),
                expense.category.value,
                expense.cents,
                format_cents(expense.cents),
            ]
        )
    return buffer.getvalue()


def to_json(expenses: Iterable[Expense]) -> str:
    """Write expenses and totals as JSON text."""
    items = list(expenses)
    document = {
        "expenses": [
            {
                "date": expense.day.isoformat(),
                "category": expense.category.value,
                "cents": expense.cents,
            }
            for expense in items
        ],
        "totals": {
            category.value: cents
            for category, cents in totals_by_category(items).items()
        },
        "total_cents": sum(expense.cents for expense in items),
    }
    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"
