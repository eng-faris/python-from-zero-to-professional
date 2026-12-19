from typing import Protocol

from ledger.models import Expense


class Store(Protocol):
    def add(self, expense: Expense) -> None: ...

    def all(self) -> list[Expense]: ...


class HalfStore:
    def all(self) -> list[Expense]:
        return []


def count(store: Store) -> int:
    return len(store.all())


print(count(HalfStore()))
