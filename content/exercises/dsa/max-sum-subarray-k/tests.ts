test("the best window sits in the middle", () => {
  expect(maxSumSubarray([2, 1, 5, 1, 3, 2], 3)).toBe(9);
});

test("a window of two", () => {
  expect(maxSumSubarray([2, 3, 4, 1, 5], 2)).toBe(7);
});

test("a window of four", () => {
  expect(maxSumSubarray([1, 4, 2, 10, 23, 3, 1, 0, 20], 4)).toBe(39);
});

test("the best window is the first one", () => {
  expect(maxSumSubarray([9, 8, 1, 1], 2)).toBe(17);
});

test("the best window is the last one", () => {
  expect(maxSumSubarray([1, 1, 1, 5, 6], 2)).toBe(11);
});

test("all negative: the best starts from the first window, not from 0", () => {
  expect(maxSumSubarray([-1, -2, -3, -4], 2)).toBe(-3);
});

test("a window of one is the largest element", () => {
  expect(maxSumSubarray([1, 3, 2], 1)).toBe(3);
});

test("k equal to the length sums the whole list", () => {
  expect(maxSumSubarray([1, 2, 3], 3)).toBe(6);
});

test("100,000 numbers with a window of 50,000", () => {
  const nums = new Array(100000).fill(1);
  expect(maxSumSubarray(nums, 50000)).toBe(50000);
});
