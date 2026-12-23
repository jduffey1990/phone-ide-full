test("each common item once, in a's order", () => {
  expect(inBoth([3, 1, 3, 2], [2, 3, 5])).toEqual([3, 2])
})

test("nothing in common", () => {
  expect(inBoth([1, 2], [3])).toEqual([])
})

test("NaN is found like any other value", () => {
  expect(inBoth([NaN, 1], [NaN])).toEqual([NaN])
})
