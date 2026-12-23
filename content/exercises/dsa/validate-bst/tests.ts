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

const _valid = (values: (number | null)[]) => isValidBst(_buildTree(values));

test("a parent between its two children is valid", () => {
  expect(_valid([2, 1, 3])).toEqual(true);
});

test("a right child smaller than its parent is invalid", () => {
  expect(_valid([5, 1, 4, null, null, 3, 6])).toEqual(false);
});

test("a node that fits its parent can still break a grandparent", () => {
  expect(_valid([5, 4, 6, null, null, 3, 7])).toEqual(false);
});

test("the same holds on the left side", () => {
  expect(_valid([5, 3, 8, 1, 6])).toEqual(false);
});

test("an empty tree is valid", () => {
  expect(_valid([])).toEqual(true);
});

test("a single node is valid", () => {
  expect(_valid([1])).toEqual(true);
});

test("an equal value on the left is invalid", () => {
  expect(_valid([2, 2])).toEqual(false);
});

test("an equal value on the right is invalid", () => {
  expect(_valid([2, null, 2])).toEqual(false);
});

test("a full three-level search tree is valid", () => {
  expect(_valid([8, 4, 12, 2, 6, 10, 14])).toEqual(true);
});

test("a bound of 0 still binds", () => {
  expect(_valid([0, null, -1])).toEqual(false);
});

test("negative values in order are valid", () => {
  expect(_valid([-5, -10, 0, null, -7])).toEqual(true);
});
