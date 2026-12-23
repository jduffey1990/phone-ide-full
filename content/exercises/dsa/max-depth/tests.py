from collections import deque


def build_tree(values):
    """Level-order list (None = no child) to a root node."""
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def left_chain(n):
    values = [1]
    for i in range(2, n + 1):
        values += [i, None]
    return values


def depth(values):
    return max_depth(build_tree(values))


def test_right_side_deeper():
    """The right side is deeper than the left"""
    assert depth([3, 9, 20, None, None, 15, 7]) == 3


def test_empty_tree():
    """An empty tree has depth 0"""
    assert depth([]) == 0


def test_single_node():
    """A single node has depth 1"""
    assert depth([1]) == 1


def test_only_right_child():
    """A missing left child does not end the path"""
    assert depth([1, None, 2]) == 2


def test_left_chain():
    """A chain counts every node on it"""
    assert depth([1, 2, None, 3, None, 4]) == 4


def test_full_tree():
    """A full tree of seven nodes has depth 3"""
    assert depth([1, 2, 3, 4, 5, 6, 7]) == 3


def test_deeper_branch_wins():
    """The deeper branch wins, not the sum of both"""
    assert depth([1, 2, 3, None, None, None, 4, None, 5]) == 4


def test_long_chain():
    """A chain 300 nodes long is 300 deep"""
    assert depth(left_chain(300)) == 300
