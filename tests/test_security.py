from fastapi.testclient import TestClient

from ledger.api import MAX_CENTS

FOOD = {"day": "2026-12-01", "category": "food", "cents": 1250}


def test_largest_allowed_amount_is_accepted(client: TestClient) -> None:
    payload = {**FOOD, "cents": MAX_CENTS}
    assert client.post("/expenses", json=payload).status_code == 201


def test_absurd_amount_is_rejected(client: TestClient) -> None:
    payload = {**FOOD, "cents": MAX_CENTS + 1}
    assert client.post("/expenses", json=payload).status_code == 422
    assert client.get("/expenses").json() == []


def test_long_title_is_rejected(client: TestClient) -> None:
    assert client.get("/report", params={"title": "x" * 81}).status_code == 422
    assert client.get("/report", params={"title": "x" * 80}).status_code == 200


def test_token_is_not_echoed_in_errors(protected_client: TestClient) -> None:
    headers = {"X-API-Token": "wrong-guess"}
    response = protected_client.post("/expenses", json=FOOD, headers=headers)
    assert response.status_code == 401
    assert "wrong-guess" not in response.text
    assert "test-token-not-real" not in response.text
