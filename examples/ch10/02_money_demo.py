from money import Money

a = Money(1999)
b = Money(501)
print(a + b)
print(repr(a))
print(a == Money(1999), a < b)
print(sorted([a, b, Money(5)]))
print(sum([a, b, Money(5)], Money(0)))
print(Money(-250))

try:
    Money(19.99)
except TypeError as error:
    print("TypeError:", error)
