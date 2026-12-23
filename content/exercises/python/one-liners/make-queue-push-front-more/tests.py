class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def queue_ok(m):
    q = m.make_queue([1, 2])
    m.push_front(q, 0)
    return m.pop_front(q) == 0 and m.pop_front(q) == 1 and list(q) == [2]


def test_make_queue___push_front___pop_front():
    """make_queue / push_front / pop_front"""
    assert queue_ok(m)


def test_rotate_right():
    """rotate_right"""
    assert rotate_right([1, 2, 3, 4], 1) == [4, 1, 2, 3]


def test_last_n_of_stream():
    """last_n_of_stream"""
    assert last_n_of_stream(range(10), 3) == [7, 8, 9]
