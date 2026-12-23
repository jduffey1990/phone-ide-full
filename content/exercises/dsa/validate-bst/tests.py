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


def valid(values):
    return is_valid_bst(build_tree(values))


def test_small_valid():
    """A parent between its two children is valid"""
    assert valid([2, 1, 3]) == True


def test_right_child_too_small():
    """A right child smaller than its parent is invalid"""
    assert valid([5, 1, 4, None, None, 3, 6]) == False


def test_grandchild_breaks_root():
    """A node that fits its parent can still break a grandparent"""
    assert valid([5, 4, 6, None, None, 3, 7]) == False


def test_left_side_grandchild():
    """The same holds on the left side"""
    assert valid([5, 3, 8, 1, 6]) == False


def test_empty_tree():
    """An empty tree is valid"""
    assert valid([]) == True


def test_single_node():
    """A single node is valid"""
    assert valid([1]) == True


def test_equal_on_left():
    """An equal value on the left is invalid"""
    assert valid([2, 2]) == False


def test_equal_on_right():
    """An equal value on the right is invalid"""
    assert valid([2, None, 2]) == False


def test_three_levels_valid():
    """A full three-level search tree is valid"""
    assert valid([8, 4, 12, 2, 6, 10, 14]) == True


def test_zero_is_a_bound():
    """A bound of 0 still binds"""
    assert valid([0, None, -1]) == False


def test_negatives_valid():
    """Negative values in order are valid"""
    assert valid([-5, -10, 0, None, -7]) == True
