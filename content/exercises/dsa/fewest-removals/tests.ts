test("[1, 3] is the one to drop", () => {
  expect(fewestRemovals([[1, 2], [2, 3], [3, 4], [1, 3]])).toBe(1);
});

test("a long interval that starts first is the one to drop, not the two short ones", () => {
  expect(fewestRemovals([[1, 100], [2, 3], [4, 5]])).toBe(1);
});

test("identical intervals overlap each other", () => {
  expect(fewestRemovals([[1, 2], [1, 2], [1, 2]])).toBe(2);
});

test("touching intervals all stay", () => {
  expect(fewestRemovals([[1, 2], [2, 3]])).toBe(0);
});

test("intervals below zero count like any other", () => {
  expect(fewestRemovals([[-10, -5], [-7, -1], [-5, 0]])).toBe(1);
});

test("nothing to remove from nothing", () => {
  expect(fewestRemovals([])).toBe(0);
});
