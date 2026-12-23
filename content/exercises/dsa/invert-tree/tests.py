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


def to_list(root):
    """Root node back to a level-order list, trailing Nones dropped."""
    if not isinstance(root, TreeNode):
        return root
    values, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        values.append(node.val if node else None)
        if node:
            queue.append(node.left)
            queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values


def mirrored(values):
    return to_list(invert_tree(build_tree(values)))


def test_full_tree():
    """A full tree is mirrored at every level"""
    assert mirrored([4, 2, 7, 1, 3, 6, 9]) == [4, 7, 2, 9, 6, 3, 1]


def test_empty_tree():
    """An empty tree stays empty"""
    assert mirrored([]) == None


def test_single_node():
    """A single node is its own mirror"""
    assert mirrored([5]) == [5]


def test_lone_left_child():
    """A lone left child becomes a right child"""
    assert mirrored([1, 2]) == [1, None, 2]


def test_below_the_root():
    """The swap also happens below the root"""
    assert mirrored([1, 2, 3, 4]) == [1, 3, 2, None, None, None, 4]


def test_left_chain():
    """A chain going left becomes a chain going right"""
    assert mirrored([1, 2, None, 3]) == [1, None, 2, None, 3]


def test_subtree_moves_whole():
    """A subtree moves across with its own children"""
    assert mirrored([1, 2, 3, None, None, 4, 5]) == [1, 3, 2, 5, 4]
