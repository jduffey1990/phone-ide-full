test("the new interval swallows every interval it overlaps", () => {
  expect(insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])).toEqual([[1, 2], [3, 10], [12, 16]]);
});

test("falls into a gap without touching anything", () => {
  expect(insert([[1, 2], [6, 9]], [3, 4])).toEqual([[1, 2], [3, 4], [6, 9]]);
});

test("intervals that only touch are merged", () => {
  expect(insert([[1, 2], [5, 6]], [2, 5])).toEqual([[1, 6]]);
});

test("before everything", () => {
  expect(insert([[3, 4]], [0, 1])).toEqual([[0, 1], [3, 4]]);
});

test("after everything", () => {
  expect(insert([[3, 4]], [6, 7])).toEqual([[3, 4], [6, 7]]);
});

test("a new interval inside an existing one changes nothing", () => {
  expect(insert([[1, 10]], [3, 4])).toEqual([[1, 10]]);
});

test("a new interval that covers everything is all that is left", () => {
  expect(insert([[2, 3], [5, 6], [8, 9]], [1, 10])).toEqual([[1, 10]]);
});

test("into an empty list", () => {
  expect(insert([], [5, 7])).toEqual([[5, 7]]);
});
