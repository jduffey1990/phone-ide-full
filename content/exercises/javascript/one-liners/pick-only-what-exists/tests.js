test("picks the listed keys", () => {
  expect(pick({ a: 1, b: 2, c: 3 }, ["a", "c"])).toEqual({ a: 1, c: 3 })
})

test("a missing key is not created", () => {
  expect(Object.keys(pick({ a: 1, b: 2 }, ["a", "z"]))).toEqual(["a"])
})

test("an inherited key is not picked", () => {
  expect(Object.keys(pick({ a: 1 }, ["toString"]))).toEqual([])
})

test("a key holding undefined is still a key", () => {
  expect(Object.keys(pick({ a: undefined }, ["a"]))).toEqual(["a"])
})
