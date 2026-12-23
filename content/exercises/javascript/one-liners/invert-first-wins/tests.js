test("swaps keys and values", () => {
  expect(invert({ a: "x", b: "y" })).toEqual({ x: "a", y: "b" })
})

test("on a shared value, the first key wins", () => {
  expect(invert({ a: "x", b: "x", c: "x" })).toEqual({ x: "a" })
})

test("number values become string keys", () => {
  expect(invert({ one: 1 })["1"]).toBe("one")
})
