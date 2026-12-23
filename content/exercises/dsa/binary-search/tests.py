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


def test_found_in_the_middle():
    """A target in the middle of the list"""
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_missing_between_two_values():
    """A value that falls between two elements is -1"""
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_first_element():
    """The first element"""
    assert binary_search([-1, 0, 3, 5, 9, 12], -1) == 0


def test_last_element():
    """The last element"""
    assert binary_search([-1, 0, 3, 5, 9, 12], 12) == 5


def test_smaller_than_everything():
    """A target smaller than everything is -1"""
    assert binary_search([1, 3], 0) == -1


def test_larger_than_everything():
    """A target larger than everything is -1"""
    assert binary_search([1, 3], 4) == -1


def test_second_of_two():
    """The second of two elements"""
    assert binary_search([1, 3], 3) == 1


def test_single_element_found():
    """A range of one element is still checked"""
    assert binary_search([5], 5) == 0


def test_single_element_missing():
    """One element that is not the target"""
    assert binary_search([5], 6) == -1


def test_empty_list():
    """An empty list holds nothing"""
    assert binary_search([], 1) == -1


def test_far_end_of_a_long_list():
    """The last of 100,000 numbers"""
    assert binary_search(EVENS, 199998) == 99999


def test_few_reads_when_found():
    """Finds one of 100,000 numbers by looking at no more than 60"""
    nums = CountedList(EVENS)
    assert [binary_search(nums, 123456), nums.reads <= 60] == [61728, True]


def test_few_reads_when_missing():
    """Gives up on a missing number after looking at no more than 60"""
    nums = CountedList(EVENS)
    assert [binary_search(nums, 7), nums.reads <= 60] == [-1, True]
