def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def nodes(head):
    out = []
    while head:
        out.append(head)
        head = head.next
    return out


def values(head):
    return [n.val for n in nodes(head)]


def test_interleaved():
    """Values come out sorted"""
    assert values(merge(build([1, 3, 5]), build([2, 3, 4]))) == [1, 2, 3, 3, 4, 5]


def test_reuses_nodes():
    """The result is made of the original nodes"""
    a, b = build([1, 4]), build([2, 3])
    originals = nodes(a) + nodes(b)
    result = nodes(merge(a, b))
    assert len(result) == 4
    assert all(any(n is o for o in originals) for n in result)


def test_ties_take_a_first():
    """On a tie, a's node comes first"""
    a, b = build([2, 2]), build([2])
    from_a = nodes(a)
    result = nodes(merge(a, b))
    assert ["a" if any(n is o for o in from_a) else "b" for n in result] == ["a", "a", "b"]


def test_one_runs_out_early():
    """When one list runs out, the rest of the other follows"""
    assert values(merge(build([1, 2]), build([3, 4, 5, 6]))) == [1, 2, 3, 4, 5, 6]


def test_a_empty():
    """An empty a gives back b"""
    assert values(merge(None, build([1, 2]))) == [1, 2]


def test_b_empty():
    """An empty b gives back a"""
    assert values(merge(build([1, 2]), None)) == [1, 2]


def test_both_empty():
    """Two empty lists merge to an empty list"""
    assert merge(None, None) is None


def test_long():
    """Two lists of 5,000 nodes"""
    merged = merge(build(list(range(0, 10_000, 2))), build(list(range(1, 10_000, 2))))
    assert values(merged) == list(range(10_000))
