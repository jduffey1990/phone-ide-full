test("the 2nd largest of six numbers", () => {
  expect(kthLargest([3, 2, 1, 5, 6, 4], 2)).toEqual(5);
});

test("duplicates each take a place in the ranking", () => {
  expect(kthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)).toEqual(4);
});

test("one number, k is 1", () => {
  expect(kthLargest([1], 1)).toEqual(1);
});

test("all equal values", () => {
  expect(kthLargest([7, 7, 7], 2)).toEqual(7);
});

test("k equal to the length gives the smallest", () => {
  expect(kthLargest([2, 1], 2)).toEqual(1);
});

test("the largest of negative numbers", () => {
  expect(kthLargest([-1, -5, -3], 1)).toEqual(-1);
});

test("the big values can arrive first", () => {
  expect(kthLargest([9, 8, 7, 1, 2, 3], 3)).toEqual(7);
});

test("the big values can arrive last", () => {
  expect(kthLargest([1, 2, 3, 7, 8, 9], 3)).toEqual(7);
});

test("20,000 numbers, k is 3", () => {
  const nums = Array.from({ length: 20000 }, (_, i) => (i * 7919) % 20011);
  const sorted = [...nums].sort((a, b) => a - b);
  expect(kthLargest(nums, 3)).toEqual(sorted[sorted.length - 3]);
});
