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


def levels(values):
    result = level_order(build_tree(values))
    return [list(level) for level in result] if isinstance(result, (list, tuple)) else result


def test_three_levels():
    """Three levels, one child missing a subtree"""
    assert levels([3, 9, 20, None, None, 15, 7]) == [[3], [9, 20], [15, 7]]


def test_single_node():
    """A single node is one level"""
    assert levels([1]) == [[1]]


def test_empty_tree():
    """An empty tree has no levels"""
    assert levels([]) == []


def test_gap_in_the_middle():
    """Left to right holds across a gap in the level"""
    assert levels([1, 2, 3, 4, None, None, 5]) == [[1], [2, 3], [4, 5]]


def test_one_node_per_level():
    """A tree that only goes left has one node per level"""
    assert levels([1, 2, None, 3, None, 4]) == [[1], [2], [3], [4]]


def test_full_tree():
    """A full tree doubles each level"""
    assert levels([1, 2, 3, 4, 5, 6, 7]) == [[1], [2, 3], [4, 5, 6, 7]]


def test_zero_and_negatives():
    """A value of 0 is still a node"""
    assert levels([0, -1, 1, None, -2]) == [[0], [-1, 1], [-2]]
