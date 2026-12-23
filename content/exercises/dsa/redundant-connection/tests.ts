test("the edge that closes a triangle", () => {
  expect(
    redundant([
      [1, 2],
      [1, 3],
      [2, 3],
    ]),
  ).toEqual([2, 3]);
});

test("the edge that closes the square, not the one added after it", () => {
  expect(
    redundant([
      [1, 2],
      [2, 3],
      [3, 4],
      [1, 4],
      [1, 5],
    ]),
  ).toEqual([1, 4]);
});

test("an edge between two nodes seen before, in separate groups, is not the answer", () => {
  expect(
    redundant([
      [3, 4],
      [1, 2],
      [2, 4],
      [3, 1],
      [2, 5],
    ]),
  ).toEqual([3, 1]);
});

test("the cycle can close in one group before the groups are joined", () => {
  expect(
    redundant([
      [1, 2],
      [3, 4],
      [4, 5],
      [3, 5],
      [2, 3],
    ]),
  ).toEqual([3, 5]);
});

test("ends connected only through several other nodes still close a cycle", () => {
  expect(
    redundant([
      [1, 2],
      [3, 4],
      [2, 3],
      [4, 5],
      [5, 1],
    ]),
  ).toEqual([5, 1]);
});

test("the edge comes back as the same pair it was given as", () => {
  expect(
    redundant([
      [2, 1],
      [3, 2],
      [3, 1],
    ]),
  ).toEqual([3, 1]);
});

test("a chain of 5,000 nodes closed at the end", () => {
  const edges = Array.from({ length: 4999 }, (_, i) => [i + 1, i + 2]);
  edges.push([5000, 1]);
  expect(redundant(edges)).toEqual([5000, 1]);
});
