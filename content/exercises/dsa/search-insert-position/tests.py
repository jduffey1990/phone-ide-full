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


EVENS = list(range(0, 200000, 2))


def test_target_present():
    """A target in the list gives its own index"""
    assert search_insert([1, 3, 5, 6], 5) == 2


def test_insert_between_two_values():
    """A missing target goes in front of the first larger value"""
    assert search_insert([1, 3, 5, 6], 2) == 1


def test_insert_past_the_end():
    """A target larger than everything goes one past the end"""
    assert search_insert([1, 3, 5, 6], 7) == 4


def test_insert_at_the_front():
    """A target smaller than everything goes at index 0"""
    assert search_insert([1, 3, 5, 6], 0) == 0


def test_last_element_present():
    """The last element gives the last index, not the length"""
    assert search_insert([1, 3, 5, 6], 6) == 3


def test_single_element_present():
    """A list of one element that is the target"""
    assert search_insert([1], 1) == 0


def test_single_element_smaller():
    """A list of one element smaller than the target"""
    assert search_insert([1], 2) == 1


def test_empty_list():
    """Anything goes at index 0 of an empty list"""
    assert search_insert([], 4) == 0


def test_long_list_miss():
    """A missing number among 100,000"""
    assert search_insert(EVENS, 77777) == 38889


def test_few_reads():
    """Places a number among 100,000 by looking at no more than 60"""
    nums = CountedList(EVENS)
    assert [search_insert(nums, 123457), nums.reads <= 60] == [61729, True]
