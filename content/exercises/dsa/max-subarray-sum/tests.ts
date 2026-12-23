test("the best run sits in the middle: 4 - 1 + 2 + 1", () => {
  expect(maxSubarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])).toBe(6);
});

test("a single number is its own run", () => {
  expect(maxSubarray([1])).toBe(1);
});

test("a single negative is still the answer: the run cannot be empty", () => {
  expect(maxSubarray([-5])).toBe(-5);
});

test("the whole list when crossing the one negative pays off", () => {
  expect(maxSubarray([5, 4, -1, 7, 8])).toBe(23);
});

test("all negative: the least negative number, not 0", () => {
  expect(maxSubarray([-3, -2, -5])).toBe(-2);
});

test("all zeros sum to 0", () => {
  expect(maxSubarray([0, 0, 0])).toBe(0);
});

test("a dip is worth crossing: 3 - 1 + 3", () => {
  expect(maxSubarray([-1, 3, -1, 3])).toBe(5);
});

test("100,000 ones", () => {
  expect(maxSubarray(new Array(100000).fill(1))).toBe(100000);
});
