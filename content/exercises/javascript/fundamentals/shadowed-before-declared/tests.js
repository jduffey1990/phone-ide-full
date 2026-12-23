test("non-members get the store discount", () => {
  expect(finalPrice(100, false)).toBeCloseTo(90)
})

test("members get both discounts", () => {
  expect(finalPrice(100, true)).toBeCloseTo(85.5)
})

test("the store discount is still 0.1", () => {
  expect(discount).toBe(0.1)
})
