const _inOrder = (pair: number[]) => [...pair].sort((a, b) => a - b);

test("the pair sits at the front", () => {
  expect(_inOrder(twoSum([2, 7, 11, 15], 9))).toEqual([0, 1]);
});

test("a number is not its own partner: 3 + 3 is not allowed in [3, 2, 4]", () => {
  expect(_inOrder(twoSum([3, 2, 4], 6))).toEqual([1, 2]);
});

test("two equal values at different indices are a pair", () => {
  expect(_inOrder(twoSum([3, 3], 6))).toEqual([0, 1]);
});

test("negative numbers", () => {
  expect(_inOrder(twoSum([-1, -2, -3, -4, -5], -8))).toEqual([2, 4]);
});

test("zeros at index 0 and at the end, target 0", () => {
  expect(_inOrder(twoSum([0, 4, 3, 0], 0))).toEqual([0, 3]);
});

test("the pair is the last two", () => {
  expect(_inOrder(twoSum([1, 5, 9, 13], 22))).toEqual([2, 3]);
});

test("values near a billion", () => {
  expect(_inOrder(twoSum([10 ** 9, 3, -(10 ** 9) + 4], 4))).toEqual([0, 2]);
});

test("10,000 numbers, pair at the very end", () => {
  const nums = Array.from({ length: 10000 }, (_, i) => i);
  expect(_inOrder(twoSum(nums, 19997))).toEqual([9998, 9999]);
});
