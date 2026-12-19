a = [1, 2, 3]
b = a
b.append(4)
print(a, b, a is b)

c = a.copy()
c.append(5)
print(a, c)

shared = [[0, 0]] * 2
shared[0][0] = 9
print(shared)

separate = []
for _ in range(2):
    separate.append([0, 0])
separate[0][0] = 9
print(separate)

expense = {"category": "food"}
try:
    print(expense["cents"])
except KeyError as error:
    print("KeyError:", error)
print("cents" in expense, "category" in expense)

merged = expense | {"cents": 1250}
print(merged, expense)
print(merged.pop("category"), merged)

pair = (1, 2)
try:
    pair[0] = 5
except TypeError as error:
    print("TypeError:", error)
