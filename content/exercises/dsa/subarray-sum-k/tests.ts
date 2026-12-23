test("overlapping subarrays count separately", () => {
  expect(subarraySum([1, 1, 1], 2)).toBe(2);
});

test("subarrays of different lengths can both match: [1, 2] and [3]", () => {
  expect(subarraySum([1, 2, 3], 3)).toBe(2);
});

test("a subarray that starts at index 0 counts", () => {
  expect(subarraySum([3], 3)).toBe(1);
});

test("a zero after a match makes one more subarray", () => {
  expect(subarraySum([1, -1, 0], 0)).toBe(3);
});

test("a running total seen several times counts once per occurrence", () => {
  expect(subarraySum([0, 0, 0], 0)).toBe(6);
});

test("negative numbers bring the running total back to an earlier value", () => {
  expect(subarraySum([3, 4, 7, 2, -3, 1, 4, 2], 7)).toBe(4);
});

test("with k = 0 the empty subarray is not counted", () => {
  expect(subarraySum([1, 2, 3], 0)).toBe(0);
});

test("no subarray matches", () => {
  expect(subarraySum([1, 2, 3], 7)).toBe(0);
});

test("an empty list has no subarrays", () => {
  expect(subarraySum([], 0)).toBe(0);
});

test("50,000 ones have 49,999 pairs", () => {
  expect(subarraySum(new Array(50000).fill(1), 2)).toBe(49999);
});
