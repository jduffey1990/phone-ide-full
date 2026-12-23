test("3 + 3 beats the greedy 4 + 1 + 1", () => {
  expect(fewestCoins([1, 3, 4], 6)).toBe(2);
});

test("an odd amount cannot be made from even coins", () => {
  expect(fewestCoins([2], 3)).toBe(-1);
});

test("an amount smaller than every coin cannot be made", () => {
  expect(fewestCoins([5, 10], 3)).toBe(-1);
});

test("zero needs no coins", () => {
  expect(fewestCoins([1, 2], 0)).toBe(0);
});

test("ordinary coins: 25 + 25 + 10 + 1 + 1 + 1", () => {
  expect(fewestCoins([1, 5, 10, 25], 63)).toBe(6);
});

test("a bigger amount with awkward coins", () => {
  expect(fewestCoins([186, 419, 83, 408], 6249)).toBe(20);
});
