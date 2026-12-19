amounts = (1250, 4999, 0, 800, 12000, 300)
total = 0
for amount in amounts:
    if amount == 0:
        continue
    if amount > 10000:
        print("Stopping: unusually large amount", amount)
        break
    total += amount
else:
    print("No large amounts found")
print("Total so far:", total)
