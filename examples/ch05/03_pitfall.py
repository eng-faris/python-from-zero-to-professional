def add_item_bad(item, items=[]):
    items.append(item)
    return items


print(add_item_bad("a"))
print(add_item_bad("b"))


def add_item_good(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print(add_item_good("a"))
print(add_item_good("b"))
