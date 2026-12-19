class Money:
    def __init__(self, cents: int) -> None:
        if not isinstance(cents, int):
            raise TypeError("cents must be an int")
        self.cents = cents

    def __repr__(self) -> str:
        return f"Money({self.cents})"

    def __str__(self) -> str:
        sign = "-" if self.cents < 0 else ""
        dollars, remainder = divmod(abs(self.cents), 100)
        return f"{sign}{dollars}.{remainder:02d}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.cents == other.cents

    def __lt__(self, other: "Money") -> bool:
        return self.cents < other.cents

    def __add__(self, other: "Money") -> "Money":
        return Money(self.cents + other.cents)
