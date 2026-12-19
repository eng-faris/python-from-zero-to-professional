print(list(range(5)))
print(list(range(2, 10, 3)))
print(list(range(5, 0, -1)))

names = ("food", "rent", "travel")
amounts = (1250, 80000, 15000)

for position, name in enumerate(names, start=1):
    print(position, name)

for name, cents in zip(names, amounts):
    print(name, cents)
