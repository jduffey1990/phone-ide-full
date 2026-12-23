class Stream:
    """A one-pass iterator with a readable repr: it can be looped over, but not sliced or indexed."""

    def __init__(self, items):
        self.items = list(items)

    def __iter__(self):
        return self

    def __next__(self):
        if not self.items:
            raise StopIteration
        return self.items.pop(0)

    def __eq__(self, other):
        return isinstance(other, Stream) and self.items == other.items

    def __repr__(self):
        return f"Stream({self.items!r})"


def test_take():
    """The first n items of an iterator that cannot be sliced, reading no further than needed. Fe"""
    args = [Stream([5, 6, 7, 8]), 2]
    assert take(*args) == [5, 6]
    assert args[0] == Stream([7, 8])
    assert take(Stream([5, 6]), 9) == [5, 6]
    args = [Stream([5, 6]), 0]
    assert take(*args) == []
    assert args[0] == Stream([5, 6])
