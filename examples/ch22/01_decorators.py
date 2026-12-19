import functools


def logged(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f"calling {function.__name__}{args}")
        result = function(*args, **kwargs)
        print(f"{function.__name__} returned {result}")
        return result

    return wrapper


def repeat(times):
    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = function(*args, **kwargs)
            return result

        return wrapper

    return decorator


def careless(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@logged
def add_tax(cents, rate_percent=15):
    """Add tax to an amount in cents."""
    return cents + cents * rate_percent // 100


print(add_tax(1000))
print(add_tax.__name__, add_tax.__doc__)


@repeat(3)
def say_hi():
    print("hi")


say_hi()


@careless
def hidden():
    """Has a docstring."""


print(hidden.__name__, hidden.__doc__)
