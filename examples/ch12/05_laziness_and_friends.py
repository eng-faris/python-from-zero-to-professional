from itertools import islice

amounts = [1250, 80000, 4999]
print({amount: amount // 100 for amount in amounts})
print({amount % 3 for amount in amounts})

big = (amount for amount in amounts if amount > 2000)
print(type(big).__name__)
print(sum(big))
print(sum(big))

print(any(amount > 50000 for amount in amounts))
print(all(amount > 50000 for amount in amounts))


def count_up():
    number = 0
    while True:
        yield number
        number += 1


print(list(islice(count_up(), 5)))
