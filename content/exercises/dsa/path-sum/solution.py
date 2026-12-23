class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def has_path_sum(root: TreeNode | None, target_sum: int) -> bool:
    if root is None:
        return False

    total = target_sum - root.val
    leaf = False
    if not root.left and not root.right:
        leaf = True
    if leaf and total == 0:
        return True
    return has_path_sum(root.left, total) or has_path_sum(root.right, total)
