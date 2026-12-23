from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []

    final, q = [], deque([root])

    while q:
        level_size = len(q)
        level_holder = []
        for _ in range(level_size):
            node = q.popleft()
            level_holder.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        final.append(level_holder)

    return final
