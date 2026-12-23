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

export function hasPathSum(root: TreeNode | null, targetSum: number): boolean {
  if (root === null) return false;
  const owed = targetSum - root.val;
  if (root.left === null && root.right === null) return owed === 0;
  return hasPathSum(root.left, owed) || hasPathSum(root.right, owed);
}
