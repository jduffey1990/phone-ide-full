test("overlapping intervals become one, the rest stay", () => {
  expect(mergeIntervals([[1, 3], [2, 6], [8, 10], [15, 18]])).toEqual([[1, 6], [8, 10], [15, 18]]);
});

test("intervals that only touch are merged", () => {
  expect(mergeIntervals([[1, 4], [4, 5]])).toEqual([[1, 5]]);
});

test("an interval inside another does not shrink it", () => {
  expect(mergeIntervals([[1, 10], [2, 3]])).toEqual([[1, 10]]);
});

test("after [1, 10] swallows [2, 3], [4, 5] is still inside it", () => {
  expect(mergeIntervals([[1, 10], [2, 3], [4, 5], [11, 12]])).toEqual([[1, 10], [11, 12]]);
});

test("input order does not matter", () => {
  expect(mergeIntervals([[5, 6], [1, 2], [2, 3]])).toEqual([[1, 3], [5, 6]]);
});

test("a long interval given last swallows everything inside it", () => {
  expect(mergeIntervals([[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]])).toEqual([[1, 10]]);
});

test("starts are ordered as numbers: 9 comes before 10 and 100", () => {
  expect(mergeIntervals([[10, 12], [9, 10], [100, 200]])).toEqual([[9, 12], [100, 200]]);
});

test("two intervals with the same end keep the earlier start", () => {
  expect(mergeIntervals([[1, 4], [0, 4]])).toEqual([[0, 4]]);
});

test("intervals with gaps between them come back sorted and separate", () => {
  expect(mergeIntervals([[5, 6], [1, 2], [3, 4]])).toEqual([[1, 2], [3, 4], [5, 6]]);
});

test("two copies of a zero-length interval are one", () => {
  expect(mergeIntervals([[0, 0], [0, 0]])).toEqual([[0, 0]]);
});

test("a single interval comes back as it is", () => {
  expect(mergeIntervals([[1, 4]])).toEqual([[1, 4]]);
});

test("no intervals gives an empty list", () => {
  expect(mergeIntervals([])).toEqual([]);
});

test("the input list and its intervals are left unchanged", () => {
  const data = [[2, 6], [1, 3]];
  mergeIntervals(data);
  expect(data).toEqual([[2, 6], [1, 3]]);
});

test("5,000 intervals with gaps between them", () => {
  const pairs = Array.from({ length: 5000 }, (_, i) => [i * 2, i * 2 + 1]);
  expect(mergeIntervals(pairs)).toEqual(pairs);
});
