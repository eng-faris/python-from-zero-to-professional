numbers = [10, 20, 30]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))
try:
    next(it)
except StopIteration:
    print("no more items")

for index, value in enumerate(numbers, start=1):
    print(index, value)

for category, cents in zip(["food", "rent"], [1250, 80000]):
    print(category, cents)
