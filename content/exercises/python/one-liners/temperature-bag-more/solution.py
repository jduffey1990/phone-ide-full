class Temperature:
    def __init__(self, c):
        self.c = c

    def __repr__(self):
        return f"Temperature(c={self.c})"


class Bag:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)


class Vec:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)

    def __add__(self, other):
        return Vec(self.x + other.x, self.y + other.y)
