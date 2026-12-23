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

// Root node back to a level-order list, trailing nulls dropped.
function _toList(root: TreeNode | null): (number | null)[] | null {
  if (!root) return null;
  const values: (number | null)[] = [];
  const queue: (TreeNode | null)[] = [root];
  while (queue.length > 0) {
    const node = queue.shift()!;
    values.push(node ? node.val : null);
    if (node) queue.push(node.left, node.right);
  }
  while (values.length > 0 && values[values.length - 1] === null) values.pop();
  return values;
}

const _mirrored = (values: (number | null)[]) =>
  _toList(invertTree(_buildTree(values)));

test("a full tree is mirrored at every level", () => {
  expect(_mirrored([4, 2, 7, 1, 3, 6, 9])).toEqual([4, 7, 2, 9, 6, 3, 1]);
});

test("an empty tree stays empty", () => {
  expect(_mirrored([])).toEqual(null);
});

test("a single node is its own mirror", () => {
  expect(_mirrored([5])).toEqual([5]);
});

test("a lone left child becomes a right child", () => {
  expect(_mirrored([1, 2])).toEqual([1, null, 2]);
});

test("the swap also happens below the root", () => {
  expect(_mirrored([1, 2, 3, 4])).toEqual([1, 3, 2, null, null, null, 4]);
});

test("a chain going left becomes a chain going right", () => {
  expect(_mirrored([1, 2, null, 3])).toEqual([1, null, 2, null, 3]);
});

test("a subtree moves across with its own children", () => {
  expect(_mirrored([1, 2, 3, null, null, 4, 5])).toEqual([1, 3, 2, 5, 4]);
});
