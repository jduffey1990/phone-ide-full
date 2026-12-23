test("a 1 surrounded by 0s is at distance 1", () => {
  const mat = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
  ];
  expect(updateMatrix(mat)).toEqual([
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
  ]);
});

test("a 1 whose neighbors are all 1s is one step farther than they are", () => {
  const mat = [
    [0, 0, 0],
    [0, 1, 0],
    [1, 1, 1],
  ];
  expect(updateMatrix(mat)).toEqual([
    [0, 0, 0],
    [0, 1, 0],
    [1, 2, 1],
  ]);
});

test("a lone 0 is at distance 0", () => {
  expect(updateMatrix([[0]])).toEqual([[0]]);
});

test("the diagonal neighbor of a 0 is two steps away", () => {
  expect(
    updateMatrix([
      [0, 1],
      [1, 1],
    ]),
  ).toEqual([
    [0, 1],
    [1, 2],
  ]);
});

test("each cell takes the nearer of two 0s", () => {
  expect(updateMatrix([[0, 1, 1, 1, 0]])).toEqual([[0, 1, 2, 1, 0]]);
});

test("distance keeps growing away from the only 0", () => {
  expect(updateMatrix([[0, 1, 1, 1, 1]])).toEqual([[0, 1, 2, 3, 4]]);
});

test("a 0 in the last cell is found from cells scanned before it", () => {
  expect(
    updateMatrix([
      [1, 1, 1],
      [1, 1, 0],
    ]),
  ).toEqual([
    [3, 2, 1],
    [2, 1, 0],
  ]);
});

test("a 100 by 100 grid with one 0 in the corner", () => {
  const n = 100;
  const mat = Array.from({ length: n }, () => new Array(n).fill(1));
  mat[0][0] = 0;
  const expected = Array.from({ length: n }, (_, r) =>
    Array.from({ length: n }, (_, c) => r + c),
  );
  expect(updateMatrix(mat)).toEqual(expected);
});
