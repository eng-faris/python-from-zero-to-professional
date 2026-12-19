"""The Ledger web API."""

import secrets
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel, Field

from ledger.config import Settings, load_settings
from ledger.models import Category, Expense
from ledger.money import format_cents
from ledger.reports import totals_by_category
from ledger.sqlite_store import SqliteStore


class ExpenseIn(BaseModel):
    day: date
    category: Category
    cents: int = Field(ge=0)


class ExpenseOut(BaseModel):
    day: date
    category: Category
    cents: int
    amount: str


def get_settings() -> Settings:
    return load_settings()


def get_store(settings: Annotated[Settings, Depends(get_settings)]) -> SqliteStore:
    return SqliteStore(settings.db_path)


def require_token(
    settings: Annotated[Settings, Depends(get_settings)],
    x_api_token: Annotated[str | None, Header()] = None,
) -> None:
    """Reject the request unless it carries the configured token, if there is one."""
    if settings.api_token is None:
        return
    given = (x_api_token or "").encode()
    if not secrets.compare_digest(given, settings.api_token.encode()):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="missing or wrong API token",
        )


StoreDep = Annotated[SqliteStore, Depends(get_store)]


def to_out(expense: Expense) -> ExpenseOut:
    return ExpenseOut(
        day=expense.day,
        category=expense.category,
        cents=expense.cents,
        amount=format_cents(expense.cents),
    )


app = FastAPI(title="Ledger")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/expenses")
def list_expenses(store: StoreDep) -> list[ExpenseOut]:
    return [to_out(expense) for expense in store.all()]


@app.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_token)],
)
def add_expense(payload: ExpenseIn, store: StoreDep) -> ExpenseOut:
    expense = Expense(payload.day, payload.category, payload.cents)
    store.add(expense)
    return to_out(expense)


@app.get("/summary")
def summary(store: StoreDep) -> dict[str, int]:
    totals = totals_by_category(store.all())
    return {category.value: cents for category, cents in totals.items()}
