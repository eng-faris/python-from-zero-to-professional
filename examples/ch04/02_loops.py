for n in range(1, 4):
    print("Expense number", n)

balance = 5000
purchases = 0
while balance > 0:
    balance -= 1500
    purchases += 1
print(purchases, balance)
