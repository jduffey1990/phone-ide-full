test("null is missing", () => {
  expect(isMissing(null)).toBe(true)
})

test("undefined is missing", () => {
  expect(isMissing(undefined)).toBe(true)
})

test("falsy values are still present", () => {
  expect([0, "", false, NaN].map(isMissing)).toEqual([false, false, false, false])
})

test("truthy values are present", () => {
  expect(["0", [], {}].map(isMissing)).toEqual([false, false, false])
})
