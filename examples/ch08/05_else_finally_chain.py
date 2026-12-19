def read_amount(text):
    try:
        value = int(text)
    except ValueError:
        print("not a number:", repr(text))
        return None
    else:
        print("parsed", value)
        return value
    finally:
        print("done with", repr(text))


print(read_amount("12"))
print(read_amount("x"))

try:
    {}["x"]
except (KeyError, IndexError) as error:
    print(type(error).__name__)

try:
    try:
        int("x")
    except ValueError as error:
        raise RuntimeError("could not load the file") from error
except RuntimeError as error:
    print(error)
    print(repr(error.__cause__))
