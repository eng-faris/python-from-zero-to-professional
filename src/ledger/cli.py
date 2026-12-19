"""Command-line interface for Ledger."""

import argparse
import logging
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from ledger.config import ConfigError, Settings, load_settings
from ledger.models import Category, Expense
from ledger.money import InvalidAmountError, format_cents, parse_amount
from ledger.reports import to_csv, to_json, totals_by_category
from ledger.sqlite_store import SqliteStore
from ledger.store import FileStore

logger = logging.getLogger(__name__)


def build_parser(settings: Settings) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledger", description="A personal expense ledger."
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=settings.db_path,
        help="the SQLite database file (default: from LEDGER_DB, else ledger.db)",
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

    report = commands.add_parser("report", help="export expenses as csv, json, or text")
    report.add_argument("--format", choices=["csv", "json", "text"], default="text")
    report.add_argument(
        "--output",
        type=Path,
        default=None,
        help="write to this file instead of the screen",
    )

    import_ = commands.add_parser("import", help="load expenses from a text file")
    import_.add_argument("source", type=Path, help="a file written by the old format")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    try:
        settings = load_settings()
    except ConfigError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    logging.basicConfig(
        level=settings.log_level, format="%(levelname)s %(name)s: %(message)s"
    )
    args = build_parser(settings).parse_args(argv)
    logger.info("using database %s", args.db)
    store = SqliteStore(args.db)

    if args.command == "add":
        try:
            cents = parse_amount(args.amount)
        except InvalidAmountError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        expense = Expense(args.date or date.today(), args.category, cents)
        store.add(expense)
        logger.info("stored one expense in %s", expense.category)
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
    elif args.command == "report":
        expenses = store.all()
        if args.format == "csv":
            text = to_csv(expenses)
        elif args.format == "json":
            text = to_json(expenses)
        else:
            text = "".join(
                f"{e.day} {e.category:<8} {format_cents(e.cents):>10}\n"
                for e in expenses
            )
        if args.output is None:
            print(text, end="")
        else:
            args.output.write_text(text, encoding="utf-8")
            print(f"wrote {args.output}")
    elif args.command == "import":
        count = store.add_many(FileStore(args.source).all())
        print(f"imported {count} expenses")
    return 0
