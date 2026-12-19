from money import Money

try:
    {Money(1): "one"}
except TypeError as error:
    print("TypeError:", error)
