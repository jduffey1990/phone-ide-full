test("a single pair", () => {
  expect(isValid("()")).toBe(true);
});

test("three kinds of bracket side by side", () => {
  expect(isValid("()[]{}")).toBe(true);
});

test("brackets nested inside each other", () => {
  expect(isValid("{[()]}")).toBe(true);
});

test("a closer of the wrong kind", () => {
  expect(isValid("(]")).toBe(false);
});

test("right counts, wrong order: ([)]", () => {
  expect(isValid("([)]")).toBe(false);
});

test("an opener that is never closed", () => {
  expect(isValid("(()")).toBe(false);
});

test("a closer with nothing open", () => {
  expect(isValid("]")).toBe(false);
});

test("a closer that comes before its opener", () => {
  expect(isValid(")(")).toBe(false);
});

test("one closer too many at the end", () => {
  expect(isValid("())")).toBe(false);
});

test("the empty string is valid", () => {
  expect(isValid("")).toBe(true);
});

test("6,000 brackets deep", () => {
  expect(isValid("([".repeat(3000) + "])".repeat(3000))).toBe(true);
});
