test("a run scattered through the list is found: 1, 2, 3, 4", () => {
  expect(longestConsecutive([100, 4, 200, 1, 3, 2])).toBe(4);
});

test("an empty list has no run", () => {
  expect(longestConsecutive([])).toBe(0);
});

test("one number is a run of 1", () => {
  expect(longestConsecutive([7])).toBe(1);
});

test("a repeated value does not lengthen the run", () => {
  expect(longestConsecutive([1, 2, 0, 1])).toBe(3);
});

test("every value belongs to one run, with a repeat", () => {
  expect(longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1])).toBe(9);
});

test("values with gaps between them are runs of 1", () => {
  expect(longestConsecutive([10, 30, 20])).toBe(1);
});

test("a run crosses from negative to positive", () => {
  expect(longestConsecutive([1, -1, 5, 0, -2])).toBe(4);
});

test("the longer of two runs wins, wherever it sits", () => {
  expect(longestConsecutive([9, 10, 11, 1, 2, 3, 4])).toBe(4);
});

test("9, 10, 11 are consecutive as numbers", () => {
  expect(longestConsecutive([10, 9, 11])).toBe(3);
});

test("50,000 values in one run finish in time", () => {
  const nums = Array.from({ length: 50000 }, (_, i) => 50000 - i);
  expect(longestConsecutive(nums)).toBe(50000);
});
