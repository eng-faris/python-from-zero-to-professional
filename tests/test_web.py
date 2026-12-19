from fastapi.testclient import TestClient

FOOD = {"day": "2026-12-01", "category": "food", "cents": 1250}
RENT = {"day": "2026-12-02", "category": "rent", "cents": 80000}


def test_empty_report(client: TestClient) -> None:
    response = client.get("/report")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "No expenses yet." in response.text


def test_report_lists_totals_largest_first(client: TestClient) -> None:
    for payload in (FOOD, FOOD, RENT):
        client.post("/expenses", json=payload)
    page = client.get("/report").text
    assert "3 expenses" in page
    assert "800.00" in page
    assert "25.00" in page
    assert "825.00" in page
    assert page.index("rent") < page.index("food")


def test_title_is_escaped(client: TestClient) -> None:
    page = client.get("/report", params={"title": "<script>alert(1)</script>"}).text
    assert "<script>" not in page
    assert "&lt;script&gt;" in page
