def normalize(combos):
    return sorted(sorted(c) for c in combos)


def test_example():
    """[2, 2, 3] and [7] make 7"""
    assert normalize(sums_to([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]


def test_no_duplicates():
    """Each combination once, whatever its order"""
    assert normalize(sums_to([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]


def test_unsorted_candidates():
    """Candidates can come in any order"""
    assert normalize(sums_to([5, 3, 2], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]


def test_two_digit_candidate():
    """A two-digit candidate still counts as larger than 3 and 4"""
    assert normalize(sums_to([10, 4, 3], 13)) == [[3, 3, 3, 4], [3, 10]]


def test_impossible():
    """No combination gives an empty list"""
    assert sums_to([4, 6], 5) == []


def test_single_candidate():
    """One candidate repeated"""
    assert normalize(sums_to([1], 3)) == [[1, 1, 1]]
