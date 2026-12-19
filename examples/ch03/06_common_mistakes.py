try:
    print("total: " + 5)
except TypeError as error:
    print("TypeError:", error)

try:
    print(int("12.50"))
except ValueError as error:
    print("ValueError:", error)

try:
    print(10 / 0)
except ZeroDivisionError as error:
    print("ZeroDivisionError:", error)

try:
    print("abc"[10])
except IndexError as error:
    print("IndexError:", error)

print(int("12"), int(12.99), float("12.5"), str(12), bool(""), bool("0"))
