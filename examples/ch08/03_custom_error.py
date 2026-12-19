class InvalidAmountError(ValueError):
    pass


def parse_amount(text: str) -> int:
    text = text.strip()
    whole, _, fraction = text.partition(".")
    if not whole.isdigit() or (fraction and not fraction.isdigit()) or len(fraction) > 2:
        raise InvalidAmountError(f"not a valid amount: {text!r}")
    return int(whole) * 100 + int((fraction + "00")[:2])


for text in ("19.99", "5", "0.5", "abc", "1.234", "-3", ""):
    try:
        print(repr(text), "->", parse_amount(text))
    except InvalidAmountError as error:
        print(repr(text), "-> error:", error)
    finally:
        pass
