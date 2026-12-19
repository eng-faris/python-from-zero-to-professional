import pytest
from fastapi.testclient import TestClient

FOOD = {"day": "2026-12-01", "category": "food", "cents": 1250}
RENT = {"day": "2026-12-02", "category": "rent", "cents": 80000}


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_starts_empty(client: TestClient) -> None:
    assert client.get("/expenses").json() == []


def test_add_then_list(client: TestClient) -> None:
    created = client.post("/expenses", json=FOOD)
    assert created.status_code == 201
    assert created.json()["amount"] == "12.50"
    listed = client.get("/expenses").json()
    assert [item["cents"] for item in listed] == [1250]


def test_summary_adds_per_category(client: TestClient) -> None:
    for payload in (FOOD, FOOD, RENT):
        client.post("/expenses", json=payload)
    assert client.get("/summary").json() == {"food": 2500, "rent": 80000}


@pytest.mark.parametrize(
    "change",
    [
        {"cents": -1},
        {"category": "fun"},
        {"day": "not-a-date"},
        {"cents": "twelve"},
    ],
    ids=["negative", "unknown-category", "bad-date", "not-a-number"],
)
def test_bad_input_is_rejected(client: TestClient, change: dict[str, object]) -> None:
    response = client.post("/expenses", json={**FOOD, **change})
    assert response.status_code == 422
    assert client.get("/expenses").json() == []


def test_missing_field_is_rejected(client: TestClient) -> None:
    response = client.post("/expenses", json={"day": "2026-12-01"})
    assert response.status_code == 422


def test_token_is_required_when_configured(protected_client: TestClient) -> None:
    assert protected_client.post("/expenses", json=FOOD).status_code == 401
    wrong = {"X-API-Token": "wrong"}
    assert (
        protected_client.post("/expenses", json=FOOD, headers=wrong).status_code == 401
    )
    right = {"X-API-Token": "test-token-not-real"}
    assert (
        protected_client.post("/expenses", json=FOOD, headers=right).status_code == 201
    )


def test_reading_needs_no_token(protected_client: TestClient) -> None:
    assert protected_client.get("/expenses").status_code == 200
