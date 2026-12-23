def valid(n, prereqs, order):
    """True when order holds every course once, each after its prerequisites."""
    if not isinstance(order, (list, tuple)) or sorted(order) != list(range(n)):
        return False
    position = {course: i for i, course in enumerate(order)}
    return all(position[needs] < position[course] for course, needs in prereqs)


def test_diamond():
    """A diamond of prerequisites comes out in a valid order"""
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert valid(4, prereqs, course_order(4, prereqs))


def test_no_prereqs():
    """With no prerequisites every course appears once"""
    assert valid(3, [], course_order(3, []))


def test_order_against_the_numbering():
    """The only valid order can run against the course numbers"""
    assert course_order(3, [[0, 2], [2, 1]]) == [1, 2, 0]


def test_waits_for_every_prerequisite():
    """A course with two prerequisites waits for the later one"""
    prereqs = [[3, 0], [3, 2], [2, 1], [1, 0]]
    assert course_order(4, prereqs) == [0, 1, 2, 3]


def test_cycle():
    """A cycle has no valid order"""
    assert course_order(3, [[0, 1], [1, 2], [2, 0]]) == []


def test_self_prereq():
    """A course that needs itself cannot be taken"""
    assert course_order(2, [[1, 1]]) == []


def test_cycle_off_to_the_side():
    """A cycle among some courses makes the whole plan impossible"""
    assert course_order(5, [[1, 0], [3, 2], [2, 3]]) == []


def test_long_chain():
    """A chain of 5,000 courses"""
    n = 5_000
    prereqs = [[i + 1, i] for i in range(n - 1)]
    assert course_order(n, prereqs) == list(range(n))
