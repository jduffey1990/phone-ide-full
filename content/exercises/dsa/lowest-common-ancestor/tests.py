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


def find(root, val):
    while root.val != val:
        root = root.left if val < root.val else root.right
    return root


def lca(values, p, q):
    root = build_tree(values)
    node = lowest_common_ancestor(root, find(root, p), find(root, q))
    return node.val if isinstance(node, TreeNode) else node


def test_split_at_root():
    """Nodes on opposite sides of the root meet at the root"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8) == 6


def test_node_is_own_ancestor():
    """A node is its own ancestor"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4) == 2


def test_siblings():
    """Two siblings meet at their parent"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5) == 4


def test_different_depths():
    """Nodes at different depths meet where their paths split"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 5) == 2


def test_right_subtree():
    """Both on the right, so the answer is on the right"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 7, 9) == 8


def test_larger_first():
    """The larger node may be given first"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 8, 2) == 6


def test_descendant_first():
    """The descendant may be given before its ancestor"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 5, 2) == 2


def test_root_is_one_of_them():
    """The root itself can be one of the two"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 6, 3) == 6


def test_same_node_twice():
    """A node paired with itself is its own answer"""
    assert lca([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 7, 7) == 7
