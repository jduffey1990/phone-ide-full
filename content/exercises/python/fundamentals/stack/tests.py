class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def stack_ok(m):
    s = m.Stack()
    if not s.is_empty() or len(s) != 0:
        return False
    s.push(1); s.push(2)
    return s.peek() == 2 and len(s) == 2 and s.pop() == 2 and s.pop() == 1 and s.is_empty()


def test_Stack():
    """Stack"""
    assert stack_ok(m)
