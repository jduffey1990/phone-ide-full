class CountedList:
    """A read-only list that counts how many of its elements were looked at."""

    def __init__(self, values):
        self._values = values
        self.reads = 0

    def __len__(self):
        return len(self._values)

    def __getitem__(self, i):
        if isinstance(i, slice):
            part = self._values[i]
            self.reads += len(part)
            return part
        self.reads += 1
        return self._values[i]

    def index(self, value, *args):
        self.reads += len(self._values)
        return self._values.index(value, *args)


def rotated(n, k):
    """0..n-1 with the first k elements moved to the back."""
    return list(range(k, n)) + list(range(k))


def test_drop_after_the_middle():
    """The drop is to the right of the middle"""
    assert find_min([3, 4, 5, 1, 2]) == 1


def test_drop_before_the_middle():
    """The drop is to the left of the middle"""
    assert find_min([6, 7, 0, 1, 2, 4, 5]) == 0


def test_not_rotated():
    """A list that is not rotated starts with its minimum"""
    assert find_min([11, 13, 15, 17]) == 11


def test_minimum_at_the_end():
    """The minimum is the last element"""
    assert find_min([2, 3, 4, 5, 1]) == 1


def test_minimum_second():
    """Only the first element was left in front of the minimum"""
    assert find_min([5, 1, 2, 3, 4]) == 1


def test_two_elements():
    """Two elements, rotated"""
    assert find_min([2, 1]) == 1


def test_single_element():
    """A single element is the minimum"""
    assert find_min([1]) == 1


def test_negative_values():
    """Negative values"""
    assert find_min([-1, 0, 4, -9, -5]) == -9


def test_few_reads():
    """Finds the minimum of 100,000 numbers by looking at no more than 60"""
    nums = CountedList(rotated(100000, 33333))
    assert [find_min(nums), nums.reads <= 60] == [0, True]
