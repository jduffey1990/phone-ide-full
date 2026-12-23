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

function _find(root: TreeNode, val: number): TreeNode {
  let node = root;
  while (node.val !== val) node = (val < node.val ? node.left : node.right)!;
  return node;
}

function _lca(values: (number | null)[], p: number, q: number) {
  const root = _buildTree(values)!;
  const node = lowestCommonAncestor(root, _find(root, p), _find(root, q));
  return node instanceof TreeNode ? node.val : node;
}

test("nodes on opposite sides of the root meet at the root", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 2, 8)).toEqual(6);
});

test("a node is its own ancestor", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 2, 4)).toEqual(2);
});

test("two siblings meet at their parent", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 3, 5)).toEqual(4);
});

test("nodes at different depths meet where their paths split", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 0, 5)).toEqual(2);
});

test("both on the right, so the answer is on the right", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 7, 9)).toEqual(8);
});

test("the larger node may be given first", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 8, 2)).toEqual(6);
});

test("the descendant may be given before its ancestor", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 5, 2)).toEqual(2);
});

test("the root itself can be one of the two", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 6, 3)).toEqual(6);
});

test("a node paired with itself is its own answer", () => {
  expect(_lca([6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], 7, 7)).toEqual(7);
});
