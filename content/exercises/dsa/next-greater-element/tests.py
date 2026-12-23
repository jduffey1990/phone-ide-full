def test_answers_come_from_the_second_list():
    """Each value is answered from where it sits in the second list"""
    assert next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]


def test_first_greater_not_the_largest():
    """The answer is the first greater value, not the largest"""
    assert next_greater_element([2], [2, 3, 5]) == [3]


def test_skips_smaller_values():
    """Smaller values in between are skipped"""
    assert next_greater_element([5], [5, 1, 2, 6]) == [6]


def test_nothing_greater_to_the_right():
    """Nothing greater to the right gives -1"""
    assert next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]


def test_greater_on_the_left_does_not_count():
    """A greater value on the left does not count"""
    assert next_greater_element([1], [9, 1]) == [-1]


def test_one_value_settles_a_falling_run():
    """One late value answers a whole falling run"""
    assert next_greater_element([1, 3, 5, 2, 4], [6, 5, 4, 3, 2, 1, 7]) == [7, 7, 7, 7, 7]


def test_order_of_the_first_list():
    """Answers follow the order of the first list"""
    assert next_greater_element([3, 1], [1, 2, 3, 4]) == [4, 2]


def test_zero_is_a_real_answer():
    """A next greater value of 0 is a real answer"""
    assert next_greater_element([-5], [-5, 0]) == [0]


def test_single_value():
    """A list of one value has nothing greater"""
    assert next_greater_element([1], [1]) == [-1]
