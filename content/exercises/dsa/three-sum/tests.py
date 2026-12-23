def any_order(triplets):
    if not isinstance(triplets, (list, tuple)):
        return triplets
    return sorted(sorted(t) for t in triplets)


def test_two_triplets():
    """Two triplets, one of them using -1 twice"""
    result = three_sum([-1, 0, 1, 2, -1, -4])
    assert any_order(result) == [[-1, -1, 2], [-1, 0, 1]]


def test_no_triplet():
    """No three numbers add up to 0"""
    assert any_order(three_sum([0, 1, 1])) == []


def test_empty():
    """An empty list has no triplets"""
    assert any_order(three_sum([])) == []


def test_two_numbers():
    """Two numbers are not enough for a triplet"""
    assert any_order(three_sum([-1, 1])) == []


def test_three_zeros():
    """Three zeros are a triplet"""
    assert any_order(three_sum([0, 0, 0])) == [[0, 0, 0]]


def test_four_zeros():
    """Four zeros still give one triplet"""
    assert any_order(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_same_values_reported_once():
    """Repeated values that form the same triplet are reported once"""
    assert any_order(three_sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]


def test_value_not_reused():
    """A value that appears once is not used twice: [-2, 1] has no [-2, 1, 1]"""
    assert any_order(three_sum([-2, 1, 3])) == []


def test_all_positive():
    """Equal positive numbers never add up to 0"""
    assert any_order(three_sum([1, 1, 1])) == []


def test_all_negative():
    """Equal negative numbers never add up to 0"""
    assert any_order(three_sum([-1, -1, -1])) == []


def test_two_digit_values():
    """Values are ordered as numbers: -10, 1, 9"""
    assert any_order(three_sum([9, -10, 1, 100])) == [[-10, 1, 9]]


def test_several_from_one_start():
    """One smallest number can start several triplets"""
    result = three_sum([-4, -1, 0, 1, 2, 3, 4, 5])
    assert any_order(result) == [[-4, -1, 5], [-4, 0, 4], [-4, 1, 3], [-1, 0, 1]]
