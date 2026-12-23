def merged(intervals):
    result = merge_intervals(intervals)
    return [list(iv) for iv in result] if isinstance(result, (list, tuple)) else result


def test_overlapping_neighbors():
    """Overlapping intervals become one, the rest stay"""
    assert merged([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]


def test_touching():
    """Intervals that only touch are merged"""
    assert merged([[1, 4], [4, 5]]) == [[1, 5]]


def test_contained_does_not_shrink():
    """An interval inside another does not shrink it"""
    assert merged([[1, 10], [2, 3]]) == [[1, 10]]


def test_compares_with_the_merged_end():
    """After [1, 10] swallows [2, 3], [4, 5] is still inside it"""
    assert merged([[1, 10], [2, 3], [4, 5], [11, 12]]) == [[1, 10], [11, 12]]


def test_unsorted_input():
    """Input order does not matter"""
    assert merged([[5, 6], [1, 2], [2, 3]]) == [[1, 3], [5, 6]]


def test_long_interval_given_last():
    """A long interval given last swallows everything inside it"""
    assert merged([[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]]) == [[1, 10]]


def test_sorted_by_number():
    """Starts are ordered as numbers: 9 comes before 10 and 100"""
    assert merged([[10, 12], [9, 10], [100, 200]]) == [[9, 12], [100, 200]]


def test_same_end():
    """Two intervals with the same end keep the earlier start"""
    assert merged([[1, 4], [0, 4]]) == [[0, 4]]


def test_disjoint():
    """Intervals with gaps between them come back sorted and separate"""
    assert merged([[5, 6], [1, 2], [3, 4]]) == [[1, 2], [3, 4], [5, 6]]


def test_identical_points():
    """Two copies of a zero-length interval are one"""
    assert merged([[0, 0], [0, 0]]) == [[0, 0]]


def test_single():
    """A single interval comes back as it is"""
    assert merged([[1, 4]]) == [[1, 4]]


def test_empty():
    """No intervals gives an empty list"""
    assert merged([]) == []


def test_input_unchanged():
    """The input list and its intervals are left unchanged"""
    data = [[2, 6], [1, 3]]
    merge_intervals(data)
    assert data == [[2, 6], [1, 3]]


def test_many():
    """5,000 intervals with gaps between them"""
    pairs = [[i, i + 1] for i in range(0, 10000, 2)]
    assert merged(pairs) == pairs
