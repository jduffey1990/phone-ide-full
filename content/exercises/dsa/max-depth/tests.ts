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

function _leftChain(n: number): (number | null)[] {
  const values: (number | null)[] = [1];
  for (let i = 2; i <= n; i++) values.push(i, null);
  return values;
}

const _depth = (values: (number | null)[]) => maxDepth(_buildTree(values));

test("the right side is deeper than the left", () => {
  expect(_depth([3, 9, 20, null, null, 15, 7])).toEqual(3);
});

test("an empty tree has depth 0", () => {
  expect(_depth([])).toEqual(0);
});

test("a single node has depth 1", () => {
  expect(_depth([1])).toEqual(1);
});

test("a missing left child does not end the path", () => {
  expect(_depth([1, null, 2])).toEqual(2);
});

test("a chain counts every node on it", () => {
  expect(_depth([1, 2, null, 3, null, 4])).toEqual(4);
});

test("a full tree of seven nodes has depth 3", () => {
  expect(_depth([1, 2, 3, 4, 5, 6, 7])).toEqual(3);
});

test("the deeper branch wins, not the sum of both", () => {
  expect(_depth([1, 2, 3, null, null, null, 4, null, 5])).toEqual(4);
});

test("a chain 300 nodes long is 300 deep", () => {
  expect(_depth(_leftChain(300))).toEqual(300);
});
