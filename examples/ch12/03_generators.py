from itertools import batched


def countdown(n):
    while n > 0:
        yield n
        n -= 1


print(list(countdown(3)))
gen = countdown(2)
print(next(gen))
print(next(gen))

squares = (n * n for n in range(5))
print(sum(squares))
print(sum(squares))

print(list(batched(range(7), 3)))


def read_amounts(lines):
    for line in lines:
        yield int(line.split(",")[2])


lines = ["2026-12-01,food,1250", "2026-12-02,rent,80000"]
print(sum(read_amounts(lines)))
