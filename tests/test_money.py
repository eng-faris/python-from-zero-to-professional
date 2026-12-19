import pytest

from ledger.money import InvalidAmountError, format_cents, parse_amount


@pytest.mark.parametrize(
    ("text", "expected"),
    [("19.99", 1999), ("5", 500), ("0.5", 50), ("0", 0), (" 7.25 ", 725)],
)
def test_parse_amount_valid(text: str, expected: int) -> None:
    assert parse_amount(text) == expected


@pytest.mark.parametrize("text", ["abc", "1.234", "-3", "", "1.2.3"])
def test_parse_amount_invalid(text: str) -> None:
    with pytest.raises(InvalidAmountError):
        parse_amount(text)


def test_format_cents() -> None:
    assert format_cents(1999) == "19.99"
    assert format_cents(5) == "0.05"
    assert format_cents(-250) == "-2.50"
