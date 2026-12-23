def filled(values):
    stack = MinStack()
    for value in values:
        stack.push(value)
    return stack


def test_min_follows_smaller_pushes():
    """The minimum follows each smaller value pushed"""
    stack = filled([5, 3, 1])
    assert stack.get_min() == 1


def test_larger_push_leaves_min():
    """Pushing a larger value leaves the minimum alone"""
    stack = filled([2, 9])
    assert stack.get_min() == 2


def test_top_is_last_pushed():
    """Top is the last value pushed, not the minimum"""
    stack = filled([-2, 0])
    assert stack.top() == 0


def test_pop_restores_previous_min():
    """Popping the minimum brings back the one before it"""
    stack = filled([-2, 0, -3])
    stack.pop()
    assert stack.get_min() == -2


def test_pop_uncovers_previous_top():
    """Pop uncovers the value underneath"""
    stack = filled([-2, 0, -3])
    stack.pop()
    assert stack.top() == 0


def test_duplicate_min_survives_one_pop():
    """A minimum pushed twice survives one pop"""
    stack = filled([5, 3, 3])
    stack.pop()
    assert stack.get_min() == 3


def test_duplicate_min_gone_after_two_pops():
    """A minimum pushed twice is gone after two pops"""
    stack = filled([5, 3, 3])
    stack.pop()
    stack.pop()
    assert stack.get_min() == 5


def test_refill_after_emptying():
    """An emptied stack forgets its old minimum"""
    stack = filled([1])
    stack.pop()
    stack.push(7)
    assert stack.get_min() == 7


def test_two_stacks_are_independent():
    """Two stacks do not share their values"""
    first = filled([1])
    second = filled([4])
    assert [first.get_min(), second.get_min()] == [1, 4]
