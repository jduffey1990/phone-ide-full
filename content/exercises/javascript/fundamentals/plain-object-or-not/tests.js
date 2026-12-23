test("objects are records", () => {
  expect([{}, { a: 1 }].map(isRecord)).toEqual([true, true])
})

test("null is not a record", () => {
  expect(isRecord(null)).toBe(false)
})

test("an array is not a record", () => {
  expect(isRecord([1, 2])).toBe(false)
})

test("primitives and functions are not records", () => {
  expect(["x", 1, undefined, true, () => {}].map(isRecord)).toEqual([false, false, false, false, false])
})
