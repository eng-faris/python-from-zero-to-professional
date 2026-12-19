"""Command-line interface for Ledger."""

import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from ledger.models import Category, Expense
from ledger.money import InvalidAmountError, format_cents, parse_amount
from ledger.reports import totals_by_category
from ledger.store import FileStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger", description="A personal expense ledger."
    )
    parser.add_argument(
        "--file",
        type=Path,
        default=Path("expenses.txt"),
        help="where expenses are stored (default: expenses.txt)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="record an expense")
    add.add_argument("category", type=Category, choices=list(Category))
    add.add_argument("amount", help="amount in dollars, such as 19.99")
    add.add_argument(
        "--date",
        type=date.fromisoformat,
        default=None,
        help="day of the expense, YYYY-MM-DD (default: today)",
    )

    commands.add_parser("list", help="show every expense")
    commands.add_parser("summary", help="show totals per category")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    store = FileStore(args.file)

    if args.command == "add":
        try:
            cents = parse_amount(args.amount)
        except InvalidAmountError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        expense = Expense(args.date or date.today(), args.category, cents)
        store.add(expense)
        print(f"added {expense.day} {expense.category} {format_cents(cents)}")
    elif args.command == "list":
        for expense in store.all():
            amount = format_cents(expense.cents)
            print(f"{expense.day} {expense.category:<8} {amount:>10}")
    elif args.command == "summary":
        totals = totals_by_category(store.all())
        ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
        for category, cents in ranked:
            print(f"{category:<8} {format_cents(cents):>10}")
        print(f"{'total':<8} {format_cents(sum(totals.values())):>10}")
    return 0
