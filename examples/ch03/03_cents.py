amount_cents = 1999
quantity = 3
total = amount_cents * quantity
print(total)

dollars, cents = divmod(total, 100)
print(dollars, cents)
print(f"{dollars}.{cents:02d}")
print(7 // 2, 7 % 2, 7 / 2)
