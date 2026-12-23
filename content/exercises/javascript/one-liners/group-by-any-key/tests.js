test("groups by first letter", () => {
  expect(groupBy(["apple", "avocado", "beet"], (w) => w[0])).toEqual({ a: ["apple", "avocado"], b: ["beet"] })
})

test("keys that exist on every object are still fresh groups", () => {
  const words = ["constructor", "toString", "constructor"]
  expect(groupBy(words, (w) => w)).toEqual({ constructor: ["constructor", "constructor"], toString: ["toString"] })
})

test("no items, no groups", () => {
  expect(groupBy([], (x) => x)).toEqual({})
})
