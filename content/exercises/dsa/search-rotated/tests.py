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


def test_target_after_the_drop():
    """A target after the drop"""
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_target_before_the_drop():
    """A target before the drop"""
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 5) == 1


def test_target_missing():
    """A value that is not in the list is -1"""
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_target_at_the_front():
    """The first element, which is the largest end of the drop"""
    assert search_rotated([5, 1, 3], 5) == 0


def test_target_at_the_back():
    """The last element"""
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 2) == 6


def test_drop_left_of_the_middle():
    """The drop sits in the left half"""
    assert search_rotated([6, 7, 0, 1, 2, 4, 5], 7) == 1


def test_not_rotated():
    """A list that is not rotated"""
    assert search_rotated([1, 2, 3, 4, 5], 3) == 2


def test_two_elements_second():
    """Two elements, rotated, target second"""
    assert search_rotated([3, 1], 1) == 1


def test_single_element_found():
    """A single element that is the target"""
    assert search_rotated([1], 1) == 0


def test_single_element_missing():
    """A single element that is not the target"""
    assert search_rotated([1], 0) == -1


def test_empty_list():
    """An empty list holds nothing"""
    assert search_rotated([], 5) == -1


def test_few_reads_when_found():
    """Finds one of 100,000 numbers by looking at no more than 120"""
    nums = CountedList(rotated(100000, 33333))
    assert [search_rotated(nums, 12345), nums.reads <= 120] == [79012, True]


def test_few_reads_when_missing():
    """Gives up on a missing number after looking at no more than 120"""
    nums = CountedList(rotated(100000, 33333))
    assert [search_rotated(nums, -1), nums.reads <= 120] == [-1, True]
