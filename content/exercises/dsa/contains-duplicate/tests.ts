test("a value repeated at the two ends is a duplicate", () => {
  expect(containsDuplicate([1, 2, 3, 1])).toBe(true);
});

test("distinct values have no duplicate", () => {
  expect(containsDuplicate([1, 2, 3, 4])).toBe(false);
});

test("an empty list has no duplicate", () => {
  expect(containsDuplicate([])).toBe(false);
});

test("one number cannot repeat", () => {
  expect(containsDuplicate([7])).toBe(false);
});

test("two equal neighbors are a duplicate", () => {
  expect(containsDuplicate([5, 5])).toBe(true);
});

test("a repeated 0 counts like any other value", () => {
  expect(containsDuplicate([0, 4, 0])).toBe(true);
});

test("-1 and 1 are different values", () => {
  expect(containsDuplicate([-1, 1])).toBe(false);
});

test("100,000 distinct numbers finish in time", () => {
  const nums = Array.from({ length: 100000 }, (_, i) => i);
  expect(containsDuplicate(nums)).toBe(false);
});
