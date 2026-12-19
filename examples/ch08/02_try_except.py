def read_amount(text):
    try:
        return int(text)
    except ValueError:
        return None


for text in ("12", "abc", ""):
    print(repr(text), "->", read_amount(text))
