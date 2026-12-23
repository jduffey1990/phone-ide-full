test("one 0 and one 1 next to each other make a run of 2", () => {
  expect(longestBalanced([0, 1, 0])).toBe(2);
});

test("the whole list can be balanced", () => {
  expect(longestBalanced([0, 0, 1, 0, 1, 1])).toBe(6);
});

test("a balanced run that starts at index 0 counts", () => {
  expect(longestBalanced([1, 1, 0, 0, 1])).toBe(4);
});

test("the run can sit in the middle", () => {
  expect(longestBalanced([1, 1, 1, 0, 1, 0, 1, 1])).toBe(4);
});

test("the run can end at the last bit", () => {
  expect(longestBalanced([1, 1, 1, 0, 0])).toBe(4);
});

test("the longest run uses the earliest position of a balance, not the latest", () => {
  expect(longestBalanced([0, 0, 1, 0, 0, 0, 1, 1])).toBe(6);
});

test("a balance first seen at index 0 is still found later", () => {
  expect(longestBalanced([1, 1, 0])).toBe(2);
});

test("all the same bit has no balanced run", () => {
  expect(longestBalanced([1, 1, 1])).toBe(0);
});

test("an empty list gives 0", () => {
  expect(longestBalanced([])).toBe(0);
});

test("50,000 alternating bits are balanced end to end", () => {
  const bits = Array.from({ length: 50000 }, (_, i) => i % 2);
  expect(longestBalanced(bits)).toBe(50000);
});
