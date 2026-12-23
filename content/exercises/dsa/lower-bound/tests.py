def by_number(a, b):
    return a - b


def test_first_of_equal_items():
    """The first of several equal items"""
    assert lower_bound([1, 3, 3, 3, 7], 3, by_number) == 1


def test_run_of_equals_at_the_front():
    """A run of equal items that starts the list gives 0"""
    assert lower_bound([3, 3, 3, 3, 7], 3, by_number) == 0


def test_missing_target():
    """A missing target gives where it would go"""
    assert lower_bound([1, 3, 7], 4, by_number) == 2


def test_below_everything():
    """Below everything is 0"""
    assert lower_bound([1, 3, 7], -5, by_number) == 0


def test_above_everything():
    """Above everything is the length"""
    assert lower_bound([1, 3, 7], 9, by_number) == 3


def test_empty_list():
    """An empty list is 0"""
    assert lower_bound([], 1, by_number) == 0


def test_records_with_their_own_order():
    """Records are ordered by compare alone"""
    events = [{"at": "2024-01-01"}, {"at": "2024-02-01"}, {"at": "2024-03-01"}]

    def by_date(a, b):
        return (a["at"] > b["at"]) - (a["at"] < b["at"])

    assert lower_bound(events, {"at": "2024-01-15"}, by_date) == 1


def test_few_comparisons():
    """1,000 items take no more than 11 comparisons"""
    calls = 0

    def counting(a, b):
        nonlocal calls
        calls += 1
        return a - b

    found = lower_bound([i * 2 for i in range(1000)], 777, counting)
    assert [found, calls <= 11] == [389, True]


def test_long_run_of_equals():
    """The first of 1,000 equal items"""
    assert lower_bound([0] + [5] * 1000 + [9], 5, by_number) == 1
