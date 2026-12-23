// Nodes 0..n-1 in a line; if loopTo is given, the last node points back to node loopTo.
function _build(n: number, loopTo: number | null = null): ListNode[] {
  const nodes = Array.from({ length: n }, (_, i) => new ListNode(i));
  for (let i = 0; i + 1 < n; i++) nodes[i].next = nodes[i + 1];
  if (loopTo !== null) nodes[n - 1].next = nodes[loopTo];
  return nodes;
}

// Position of the node cycleStart returns, null for null, -1 for anything else.
function _foundAt(n: number, loopTo: number | null = null): number | null {
  const nodes = _build(n, loopTo);
  const found = cycleStart(nodes[0]);
  return found === null ? null : nodes.indexOf(found);
}

test("finds the node the tail points back to", () => {
  expect(_foundAt(5, 1)).toBe(1);
});

test("the head itself starts the cycle", () => {
  expect(_foundAt(4, 0)).toBe(0);
});

test("a last node pointing at itself", () => {
  expect(_foundAt(3, 2)).toBe(2);
});

test("a long lead-in to a short cycle", () => {
  expect(_foundAt(12, 9)).toBe(9);
});

test("a list that ends has no cycle", () => {
  expect(_foundAt(6)).toBe(null);
});

test("a single node that ends has no cycle", () => {
  expect(_foundAt(1)).toBe(null);
});

test("an empty list has no cycle", () => {
  expect(cycleStart(null)).toBe(null);
});

test("20,000 nodes with the cycle starting at 7,000", () => {
  expect(_foundAt(20000, 7000)).toBe(7000);
});
