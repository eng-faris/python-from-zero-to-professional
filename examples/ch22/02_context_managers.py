from contextlib import contextmanager, suppress


class Announce:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print("enter", self.name)
        return self

    def __exit__(self, exc_type, exc, traceback):
        print("exit", self.name, exc_type.__name__ if exc_type else None)
        return False


with Announce("a") as a:
    print("inside", a.name)

try:
    with Announce("b"):
        raise ValueError("boom")
except ValueError as error:
    print("caught", error)


@contextmanager
def announce(name):
    print("start", name)
    try:
        yield name.upper()
    finally:
        print("stop", name)


with announce("c") as value:
    print("inside", value)

with suppress(FileNotFoundError):
    open("no-such-file.txt")
print("continued")

with Announce("outer"), Announce("inner"):
    print("both open")
