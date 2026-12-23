test("the pivot sits in the middle", () => {
  expect(pivotIndex([1, 7, 3, 6, 5, 6])).toBe(3);
});

test("no index balances", () => {
  expect(pivotIndex([1, 2, 3])).toBe(-1);
});

test("the first index works when everything after it sums to 0", () => {
  expect(pivotIndex([2, 1, -1])).toBe(0);
});

test("the last index works when everything before it sums to 0", () => {
  expect(pivotIndex([1, -1, 2])).toBe(2);
});

test("the element at the pivot is on neither side", () => {
  expect(pivotIndex([2, 5, 2])).toBe(1);
});

test("when several indices balance, the leftmost wins", () => {
  expect(pivotIndex([0, 0, 0])).toBe(0);
});

test("a single element has two empty sides", () => {
  expect(pivotIndex([5])).toBe(0);
});

test("an empty list has no pivot", () => {
  expect(pivotIndex([])).toBe(-1);
});

test("100,001 ones balance at the middle", () => {
  expect(pivotIndex(new Array(100001).fill(1))).toBe(50000);
});
