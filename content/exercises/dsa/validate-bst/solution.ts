export class TreeNode {
  val: number;
  left: TreeNode | null;
  right: TreeNode | null;

  constructor(
    val = 0,
    left: TreeNode | null = null,
    right: TreeNode | null = null,
  ) {
    this.val = val;
    this.left = left;
    this.right = right;
  }
}

export function isValidBst(root: TreeNode | null): boolean {
  const inRange = (
    node: TreeNode | null,
    low: number,
    high: number,
  ): boolean => {
    if (node === null) return true;
    if (node.val <= low || node.val >= high) return false;
    return (
      inRange(node.left, low, node.val) && inRange(node.right, node.val, high)
    );
  };
  return inRange(root, -Infinity, Infinity);
}
