from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from ledger.api import app, get_settings
from ledger.config import Settings


@pytest.fixture
def sample_line() -> str:
    return "2026-12-03,food,4999"


def make_settings(folder: Path, token: str | None = None) -> Settings:
    return Settings(db_path=folder / "test.db", log_level="WARNING", api_token=token)


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    app.dependency_overrides[get_settings] = lambda: make_settings(tmp_path)
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def protected_client(tmp_path: Path) -> Iterator[TestClient]:
    settings = make_settings(tmp_path, token="test-token-not-real")
    app.dependency_overrides[get_settings] = lambda: settings
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
