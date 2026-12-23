// Level-order list (null = no child) to a root node.
function _buildTree(values: (number | null)[]): TreeNode | null {
  if (values.length === 0 || values[0] === null) return null;
  const root = new TreeNode(values[0]);
  const queue: TreeNode[] = [root];
  let i = 1;
  while (queue.length > 0 && i < values.length) {
    const node = queue.shift()!;
    for (const side of ["left", "right"] as const) {
      const value = i < values.length ? values[i] : null;
      if (value !== null) {
        node[side] = new TreeNode(value);
        queue.push(node[side]!);
      }
      i += 1;
    }
  }
  return root;
}

const _levels = (values: (number | null)[]) => levelOrder(_buildTree(values));

test("three levels, one child missing a subtree", () => {
  expect(_levels([3, 9, 20, null, null, 15, 7])).toEqual([[3], [9, 20], [15, 7]]);
});

test("a single node is one level", () => {
  expect(_levels([1])).toEqual([[1]]);
});

test("an empty tree has no levels", () => {
  expect(_levels([])).toEqual([]);
});

test("left to right holds across a gap in the level", () => {
  expect(_levels([1, 2, 3, 4, null, null, 5])).toEqual([[1], [2, 3], [4, 5]]);
});

test("a tree that only goes left has one node per level", () => {
  expect(_levels([1, 2, null, 3, null, 4])).toEqual([[1], [2], [3], [4]]);
});

test("a full tree doubles each level", () => {
  expect(_levels([1, 2, 3, 4, 5, 6, 7])).toEqual([[1], [2, 3], [4, 5, 6, 7]]);
});

test("a value of 0 is still a node", () => {
  expect(_levels([0, -1, 1, null, -2])).toEqual([[0], [-1, 1], [-2]]);
});
