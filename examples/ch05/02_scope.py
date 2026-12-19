total = 100


def change_local():
    total = 5
    return total


print(change_local())
print(total)


def min_max(values):
    return min(values), max(values)


low, high = min_max([30, 5, 99])
print(low, high)
