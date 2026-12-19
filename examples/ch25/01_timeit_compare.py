import sys
import timeit
import tracemalloc

sys.path.insert(0, "../book/code/ch25")

from slow_report import fast_totals, make_expenses, slow_totals  # noqa: E402

expenses = make_expenses(20000)

slow = min(timeit.repeat(lambda: slow_totals(expenses), number=3, repeat=3))
fast = min(timeit.repeat(lambda: fast_totals(expenses), number=3, repeat=3))
print("fast version is quicker:", fast < slow)

tracemalloc.start()
make_expenses(20000)
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("peak memory is above zero:", peak > 0)

items_list = list(range(100000))
items_set = set(items_list)
in_list = min(timeit.repeat(lambda: 99999 in items_list, number=200, repeat=3))
in_set = min(timeit.repeat(lambda: 99999 in items_set, number=200, repeat=3))
print("set lookup is quicker than list lookup:", in_set < in_list)
