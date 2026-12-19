from ledger.money import format_cents


def test_format_wrong_expectation() -> None:
    assert format_cents(5) == "0.5"
