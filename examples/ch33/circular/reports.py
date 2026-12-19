from models import Item


def describe(item):
    return f"item {item.name}"


def make_default():
    return Item("default")
