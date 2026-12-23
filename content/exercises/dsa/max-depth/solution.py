class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root: TreeNode | None) -> int:
    def get_depth(root, total):
        if not root:
            return total

        total += 1

        return max(get_depth(root.left, total), get_depth(root.right, total))

    return get_depth(root, 0)
