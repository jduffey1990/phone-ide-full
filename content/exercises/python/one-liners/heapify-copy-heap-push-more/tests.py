class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def heap_ok(m):
    h = m.heapify_copy([3, 1, 2])
    if h[0] != 1 or len(h) != 3:
        return False
    m.heap_push(h, 0)
    return m.heap_peek(h) == 0 and m.heap_pop(h) == 0 and m.heap_pop(h) == 1


def test_heapify_copy___heap_push___heap_pop___heap_peek():
    """heapify_copy / heap_push / heap_pop / heap_peek"""
    assert heap_ok(m)


def test_k_largest():
    """k_largest"""
    assert k_largest([1, 5, 3, 9], 2) == [9, 5]


def test_k_smallest():
    """k_smallest"""
    assert k_smallest([1, 5, 3, 9], 2) == [1, 3]
