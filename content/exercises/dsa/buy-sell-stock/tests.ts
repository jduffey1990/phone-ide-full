test("buys at the low and sells at the later high", () => {
  expect(maxProfit([7, 1, 5, 3, 6, 4])).toBe(5);
});

test("a falling market has no profit", () => {
  expect(maxProfit([7, 6, 4, 3, 1])).toBe(0);
});

test("the sale comes after the purchase: the 1 is too late for the 4", () => {
  expect(maxProfit([2, 4, 1])).toBe(2);
});

test("a new low after an early high is still used by later days", () => {
  expect(maxProfit([9, 1, 3])).toBe(2);
});

test("the best trade need not buy at the lowest price", () => {
  expect(maxProfit([3, 8, 1, 4])).toBe(5);
});

test("flat prices make nothing", () => {
  expect(maxProfit([4, 4, 4])).toBe(0);
});

test("one day cannot trade", () => {
  expect(maxProfit([5])).toBe(0);
});

test("no days, no profit", () => {
  expect(maxProfit([])).toBe(0);
});

test("100,000 rising days", () => {
  const prices = Array.from({ length: 100000 }, (_, i) => i);
  expect(maxProfit(prices)).toBe(99999);
});
