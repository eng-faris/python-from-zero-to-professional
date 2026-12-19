for value in (0, 5, "", "ledger", [], [1], None):
    if value:
        print(repr(value), "counts as true")
    else:
        print(repr(value), "counts as false")

amount_cents = 4999
print(1000 <= amount_cents < 10000)
print(amount_cents > 1000 and amount_cents % 100 == 99)
print(not amount_cents == 0)
print(amount_cents == 4999.0, amount_cents is None)
