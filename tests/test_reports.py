import csv
import io
import json
from datetime import date

from ledger.models import Category, Expense
from ledger.reports import to_csv, to_json, totals_by_category

EXPENSES = [
    Expense(date(2026, 12, 1), Category.FOOD, 1250),
    Expense(date(2026, 12, 2), Category.RENT, 80000),
    Expense(date(2026, 12, 3), Category.FOOD, 4999),
]


def test_totals_by_category() -> None:
    assert totals_by_category(EXPENSES) == {
        Category.FOOD: 6249,
        Category.RENT: 80000,
    }


def test_totals_of_nothing() -> None:
    assert totals_by_category([]) == {}


def test_csv_has_header_and_rows() -> None:
    rows = list(csv.reader(io.StringIO(to_csv(EXPENSES))))
    assert rows[0] == ["date", "category", "cents", "amount"]
    assert rows[1] == ["2026-12-01", "food", "1250", "12.50"]
    assert len(rows) == 4


def test_json_round_trip() -> None:
    document = json.loads(to_json(EXPENSES))
    assert document["total_cents"] == 86249
    assert document["totals"] == {"food": 6249, "rent": 80000}
    assert len(document["expenses"]) == 3
