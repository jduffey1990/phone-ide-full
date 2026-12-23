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


def has_path(values, target):
    return has_path_sum(build_tree(values), target)


def test_left_path():
    """A path down the left side reaches the target"""
    assert has_path([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22) == True


def test_right_path():
    """A path down the right side reaches the target"""
    assert has_path([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 26) == True


def test_must_end_at_leaf():
    """A path that stops above a leaf does not count"""
    assert has_path([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 9) == False


def test_no_path():
    """No path adds up to the target"""
    assert has_path([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 100) == False


def test_empty_tree():
    """An empty tree has no paths, even for a target of 0"""
    assert has_path([], 0) == False


def test_single_node():
    """A single node is a path of one"""
    assert has_path([7], 7) == True


def test_one_child_is_not_a_leaf():
    """A node with one child is not a leaf"""
    assert has_path([1, 2], 1) == False


def test_negative_values():
    """Negative values add up like any others"""
    assert has_path([-2, None, -3], -5) == True


def test_overshoot_then_come_back():
    """A path may pass the target, then come back down to it"""
    assert has_path([10, -5], 5) == True


def test_zero_leaf():
    """A leaf holding 0 still has to be reached"""
    assert has_path([3, 0], 3) == True
