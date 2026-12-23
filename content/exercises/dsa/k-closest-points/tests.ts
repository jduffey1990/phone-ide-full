const _closest = (points: number[][], k: number) =>
  [...kClosest(points, k)]
    .map((p) => [...p])
    .sort((a, b) => a[0] - b[0] || a[1] - b[1]);

test("the nearer of two points", () => {
  expect(
    _closest(
      [
        [1, 3],
        [-2, 2],
      ],
      1,
    ),
  ).toEqual([[-2, 2]]);
});

test("two of three, leaving out the farthest", () => {
  expect(
    _closest(
      [
        [3, 3],
        [5, -1],
        [-2, 4],
      ],
      2,
    ),
  ).toEqual([
    [-2, 4],
    [3, 3],
  ]);
});

test("k equal to the number of points returns them all", () => {
  expect(
    _closest(
      [
        [0, 1],
        [1, 0],
      ],
      2,
    ),
  ).toEqual([
    [0, 1],
    [1, 0],
  ]);
});

test("the farthest point arrives last", () => {
  expect(
    _closest(
      [
        [1, 1],
        [2, 2],
        [3, 3],
        [4, 4],
      ],
      3,
    ),
  ).toEqual([
    [1, 1],
    [2, 2],
    [3, 3],
  ]);
});

test("the farthest point arrives first", () => {
  expect(
    _closest(
      [
        [4, 4],
        [3, 3],
        [2, 2],
        [1, 1],
      ],
      3,
    ),
  ).toEqual([
    [1, 1],
    [2, 2],
    [3, 3],
  ]);
});

test("distance is straight-line: [2, 2] is nearer than [0, 3]", () => {
  expect(
    _closest(
      [
        [0, 3],
        [2, 2],
      ],
      1,
    ),
  ).toEqual([[2, 2]]);
});

test("a negative coordinate is as far as a positive one", () => {
  expect(
    _closest(
      [
        [-5, 0],
        [1, 1],
        [0, -2],
      ],
      2,
    ),
  ).toEqual([
    [0, -2],
    [1, 1],
  ]);
});

test("the origin itself is the closest point there is", () => {
  expect(
    _closest(
      [
        [2, 1],
        [0, 0],
        [-1, 2],
      ],
      1,
    ),
  ).toEqual([[0, 0]]);
});

test("20,000 points on a line, the 2 nearest", () => {
  const points = Array.from({ length: 20000 }, (_, i) => [20000 - i, 0]);
  expect(_closest(points, 2)).toEqual([
    [1, 0],
    [2, 0],
  ]);
});
