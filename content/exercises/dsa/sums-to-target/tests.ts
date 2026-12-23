// Order-free form: each combination sorted by value and written as JSON, then the whole list sorted.
const _normalize = (combos: number[][]) =>
  combos.map((c) => JSON.stringify([...c].sort((a, b) => a - b))).sort();

test("[2, 2, 3] and [7] make 7", () => {
  expect(_normalize(sumsTo([2, 3, 6, 7], 7))).toEqual(_normalize([[2, 2, 3], [7]]));
});

test("each combination once, whatever its order", () => {
  expect(_normalize(sumsTo([2, 3, 5], 8))).toEqual(_normalize([[2, 2, 2, 2], [2, 3, 3], [3, 5]]));
});

test("candidates can come in any order", () => {
  expect(_normalize(sumsTo([5, 3, 2], 8))).toEqual(_normalize([[2, 2, 2, 2], [2, 3, 3], [3, 5]]));
});

test("a two-digit candidate still counts as larger than 3 and 4", () => {
  expect(_normalize(sumsTo([10, 4, 3], 13))).toEqual(_normalize([[3, 3, 3, 4], [3, 10]]));
});

test("no combination gives an empty list", () => {
  expect(sumsTo([4, 6], 5)).toEqual([]);
});

test("one candidate repeated", () => {
  expect(_normalize(sumsTo([1], 3))).toEqual(_normalize([[1, 1, 1]]));
});
