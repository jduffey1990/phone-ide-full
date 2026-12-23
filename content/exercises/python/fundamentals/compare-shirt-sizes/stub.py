_ORDER = ["XS", "S", "M", "L", "XL"]


class Size:

    def __init__(self, label: str):
        self.label = label

    def __eq__(self, other):
        if not isinstance(other, Size):
            return NotImplemented
        return self.label == other.label

    def __lt__(self, other):
        if not isinstance(other, Size):
            return NotImplemented
        return _ORDER.index(self.label) < _ORDER.index(other.label)
