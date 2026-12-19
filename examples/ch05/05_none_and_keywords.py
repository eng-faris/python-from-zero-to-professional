def show_total(cents):
    print(cents)


result = show_total(5)
print(result)


def safe_divide(a, b):
    """Return a / b, or None when b is zero."""
    if b == 0:
        return None
    return a / b


print(safe_divide(1, 2), safe_divide(1, 0))
print(safe_divide.__doc__)


def add_ten(number):
    return number + 10


def apply_twice(function, value):
    return function(function(value))


print(apply_twice(add_ten, 1))
print(apply_twice(str.upper, "a"))


def convert(cents, *, currency="USD"):
    return f"{cents} {currency}"


print(convert(100, currency="EUR"))
try:
    print(convert(100, "EUR"))
except TypeError as error:
    print("TypeError:", error)
