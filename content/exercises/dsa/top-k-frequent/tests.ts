const _top = (nums: number[], k: number) =>
  [...topKFrequent(nums, k)].sort((a, b) => a - b);

test("the two most frequent of three values", () => {
  expect(_top([1, 1, 1, 2, 2, 3], 2)).toEqual([1, 2]);
});

test("a single value", () => {
  expect(_top([1], 1)).toEqual([1]);
});

test("the most frequent value can be the last one seen", () => {
  expect(_top([4, 4, 4, 5, 5, 6, 6, 6, 6], 1)).toEqual([6]);
});

test("frequency decides, not how large the value is", () => {
  expect(_top([-1, -1, 2], 1)).toEqual([-1]);
});

test("three of four values, dropping the rarest", () => {
  expect(_top([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], 3)).toEqual([2, 3, 4]);
});

test("0 is a value like any other", () => {
  expect(_top([3, 0, 1, 0], 1)).toEqual([0]);
});

test("k equal to the number of distinct values returns them all", () => {
  expect(_top([5, 3, 5, 3, 9], 3)).toEqual([3, 5, 9]);
});

test("each value appears once in the result", () => {
  expect(_top([7, 7, 7, 8, 8, 9], 2)).toEqual([7, 8]);
});

test("negative values are counted the same way", () => {
  expect(_top([-1, -1, 2, 2, 3], 2)).toEqual([-1, 2]);
});

test("50,000 distinct values, two of them repeated", () => {
  const nums = Array.from({ length: 50000 }, (_, i) => i);
  nums.push(42, 42, 42, 7, 7);
  expect(_top(nums, 2)).toEqual([7, 42]);
});
