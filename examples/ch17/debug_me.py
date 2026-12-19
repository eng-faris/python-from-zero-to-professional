def average(values):
    total = 0
    for value in values:
        total += value
    return total / len(values)


print(average([100, 200, 300]))
print(average([]))
