from functools import cache, partial

calls = 0


@cache
def slow_square(number):
    global calls
    calls += 1
    return number * number


print(slow_square(4), slow_square(4), slow_square(5))
print(calls)
print(slow_square.cache_info())


def convert(cents, currency, rate):
    return f"{cents * rate // 100} {currency}"


to_eur = partial(convert, currency="EUR", rate=92)
print(to_eur(1000))
