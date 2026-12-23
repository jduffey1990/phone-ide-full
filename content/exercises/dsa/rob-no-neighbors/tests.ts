test("every other house: 2 + 9 + 1", () => {
  expect(bestTake([2, 7, 9, 3, 1])).toBe(12);
});

test("the best can skip two houses in a row: 2 + 2", () => {
  expect(bestTake([2, 1, 1, 2])).toBe(4);
});

test("taking the largest first is not best: 5 + 5 beats 6", () => {
  expect(bestTake([5, 6, 5])).toBe(10);
});

test("three smaller houses beat the two largest: 3 + 4 + 6", () => {
  expect(bestTake([3, 5, 4, 1, 6])).toBe(13);
});

test("no houses, nothing to take", () => {
  expect(bestTake([])).toBe(0);
});

test("one house is taken", () => {
  expect(bestTake([4])).toBe(4);
});

test("two houses: only the larger one", () => {
  expect(bestTake([4, 9])).toBe(9);
});
