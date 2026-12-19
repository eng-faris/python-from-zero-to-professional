from reports import describe


class Item:
    def __init__(self, name):
        self.name = name

    def label(self):
        return describe(self)
