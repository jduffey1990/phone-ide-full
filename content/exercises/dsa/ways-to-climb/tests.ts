test("one to five steps: 1, 2, 3, 5, 8", () => {
  expect([1, 2, 3, 4, 5].map((n) => countSteps(n))).toEqual([1, 2, 3, 5, 8]);
});

test("no steps: one way, make no moves", () => {
  expect(countSteps(0)).toBe(1);
});

test("ten steps", () => {
  expect(countSteps(10)).toBe(89);
});

test("forty-five steps: the count no longer fits in 32 bits", () => {
  expect(countSteps(45)).toBe(1836311903);
});

test("seventy steps, instantly", () => {
  expect(countSteps(70)).toBe(308061521170129);
});
