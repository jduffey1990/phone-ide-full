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

const _hasPath = (values: (number | null)[], target: number) =>
  hasPathSum(_buildTree(values), target);

test("a path down the left side reaches the target", () => {
  expect(
    _hasPath([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 22),
  ).toEqual(true);
});

test("a path down the right side reaches the target", () => {
  expect(
    _hasPath([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 26),
  ).toEqual(true);
});

test("a path that stops above a leaf does not count", () => {
  expect(
    _hasPath([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 9),
  ).toEqual(false);
});

test("no path adds up to the target", () => {
  expect(
    _hasPath([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 100),
  ).toEqual(false);
});

test("an empty tree has no paths, even for a target of 0", () => {
  expect(_hasPath([], 0)).toEqual(false);
});

test("a single node is a path of one", () => {
  expect(_hasPath([7], 7)).toEqual(true);
});

test("a node with one child is not a leaf", () => {
  expect(_hasPath([1, 2], 1)).toEqual(false);
});

test("negative values add up like any others", () => {
  expect(_hasPath([-2, null, -3], -5)).toEqual(true);
});

test("a path may pass the target, then come back down to it", () => {
  expect(_hasPath([10, -5], 5)).toEqual(true);
});

test("a leaf holding 0 still has to be reached", () => {
  expect(_hasPath([3, 0], 3)).toEqual(true);
});
