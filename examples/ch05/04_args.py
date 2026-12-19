def total_of(*amounts):
    return sum(amounts)


def describe(**fields):
    for key, value in fields.items():
        print(key, "=", value)


print(total_of(100, 250, 50))
describe(category="food", cents=1250)
