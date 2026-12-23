def test_triangle():
    """The edge that closes a triangle"""
    assert redundant([[1, 2], [1, 3], [2, 3]]) == [2, 3]


def test_square_with_tail():
    """The edge that closes the square, not the one added after it"""
    assert redundant([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]


def test_seen_is_not_connected():
    """An edge between two nodes seen before, in separate groups, is not the answer"""
    assert redundant([[3, 4], [1, 2], [2, 4], [3, 1], [2, 5]]) == [3, 1]


def test_cycle_inside_one_group():
    """The cycle can close in one group before the groups are joined"""
    assert redundant([[1, 2], [3, 4], [4, 5], [3, 5], [2, 3]]) == [3, 5]


def test_connected_through_many_nodes():
    """Ends connected only through several other nodes still close a cycle"""
    assert redundant([[1, 2], [3, 4], [2, 3], [4, 5], [5, 1]]) == [5, 1]


def test_pair_keeps_its_order():
    """The edge comes back as the same pair it was given as"""
    assert redundant([[2, 1], [3, 2], [3, 1]]) == [3, 1]


def test_long_chain():
    """A chain of 5,000 nodes closed at the end"""
    edges = [[i, i + 1] for i in range(1, 5_000)] + [[5_000, 1]]
    assert redundant(edges) == [5_000, 1]
