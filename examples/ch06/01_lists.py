amounts = [1250, 4999, 800]
amounts.append(300)
print(amounts)
print(amounts[0], amounts[-1])
print(amounts[1:3])
amounts.sort()
print(amounts)
print(len(amounts), sum(amounts), max(amounts))
print(sorted(amounts, reverse=True))
