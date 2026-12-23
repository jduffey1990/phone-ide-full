test("four piles in eight hours", () => {
  expect(minEatingSpeed([3, 6, 7, 11], 8)).toBe(4);
});

test("one hour per pile: the speed is the biggest pile", () => {
  expect(minEatingSpeed([30, 11, 23, 4, 20], 5)).toBe(30);
});

test("one spare hour lets the biggest pile take two", () => {
  expect(minEatingSpeed([30, 11, 23, 4, 20], 6)).toBe(23);
});

test("a pile left partly eaten still costs a whole hour", () => {
  expect(minEatingSpeed([10], 3)).toBe(4);
});

test("the answer can be slower than the smallest pile", () => {
  expect(minEatingSpeed([2, 2], 8)).toBe(1);
});

test("speed 1 when the hours cover every banana", () => {
  expect(minEatingSpeed([1, 1, 1, 1], 4)).toBe(1);
});

test("hours beyond one per banana cannot push the speed below 1", () => {
  expect(minEatingSpeed([3], 100)).toBe(1);
});

test("a pile of a billion bananas in two hours", () => {
  expect(minEatingSpeed([1000000000], 2)).toBe(500000000);
});

test("a thousand big piles", () => {
  const piles = new Array(1000).fill(1000000000);
  expect(minEatingSpeed(piles, 3000)).toBe(333333334);
});
