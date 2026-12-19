"""Money helpers for Ledger. Every amount is a whole number of cents."""


class InvalidAmountError(ValueError):
    """Raised when text cannot be read as a money amount."""


def parse_amount(text: str) -> int:
    """Turn text such as "19.99" into whole cents (1999)."""
    text = text.strip()
    whole, _, fraction = text.partition(".")
    if (
        not whole.isdigit()
        or (fraction and not fraction.isdigit())
        or len(fraction) > 2
    ):
        raise InvalidAmountError(f"not a valid amount: {text!r}")
    return int(whole) * 100 + int((fraction + "00")[:2])


def format_cents(cents: int) -> str:
    """Turn whole cents (1999) into text ("19.99")."""
    sign = "-" if cents < 0 else ""
    dollars, remainder = divmod(abs(cents), 100)
    return f"{sign}{dollars}.{remainder:02d}"
