const nested = [1, [2, [3, [4]]]]

test("one level by default", () => {
  expect(flatten(nested)).toEqual([1, 2, [3, [4]]])
})

test("two levels", () => {
  expect(flatten(nested, 2)).toEqual([1, 2, 3, [4]])
})

test("all the way down", () => {
  expect(flatten(nested, Infinity)).toEqual([1, 2, 3, 4])
})

test("depth 0 is a shallow copy", () => {
  const result = flatten(nested, 0)
  expect(result).toEqual(nested)
  expect(result === nested).toBe(false)
})
