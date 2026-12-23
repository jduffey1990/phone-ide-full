test("drops the listed keys", () => {
  expect(omit({ a: 1, b: 2, c: 3 }, ["b", "c"])).toEqual({ a: 1 })
})

test("the original keeps every key", () => {
  const obj = { a: 1, b: 2 }
  omit(obj, ["b"])
  expect(obj).toEqual({ a: 1, b: 2 })
})

test("keys that are not there are ignored", () => {
  expect(omit({ a: 1 }, ["z"])).toEqual({ a: 1 })
})
