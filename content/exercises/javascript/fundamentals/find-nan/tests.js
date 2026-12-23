test("finds an ordinary value", () => {
  expect(contains(["a", "b"], "b")).toBe(true)
})

test("finds NaN", () => {
  expect(contains([1, NaN], NaN)).toBe(true)
})

test("0 and -0 are the same value here", () => {
  expect(contains([0], -0)).toBe(true)
})

test("a missing value is not found", () => {
  expect(contains([1, 2], 3)).toBe(false)
})
