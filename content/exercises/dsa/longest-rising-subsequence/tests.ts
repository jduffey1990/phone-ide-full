test("skips items to find 2, 3, 7, 18", () => {
  expect(longestRising([10, 9, 2, 5, 3, 7, 101, 18])).toBe(4);
});

test("equal numbers do not count as rising", () => {
  expect(longestRising([7, 7, 7, 7])).toBe(1);
});

test("a repeated number is used once: 1, 2, 3", () => {
  expect(longestRising([1, 2, 2, 3])).toBe(3);
});

test("a later, lower start can still win: 0, 1, 2, 3", () => {
  expect(longestRising([0, 1, 0, 3, 2, 3])).toBe(4);
});

test("a smaller number late on does not make a longer run: 3, 8, 9", () => {
  expect(longestRising([4, 10, 4, 3, 8, 9])).toBe(3);
});

test("an empty list has length 0", () => {
  expect(longestRising([])).toBe(0);
});

test("a single number is a subsequence of length 1", () => {
  expect(longestRising([5])).toBe(1);
});

test("a falling list has no pair that rises", () => {
  expect(longestRising([5, 4, 3])).toBe(1);
});
