test("0.1 + 0.2 is exactly 0.3", () => {
  expect(total([0.1, 0.2])).toBe(0.3)
})

test("several prices add up exactly", () => {
  expect(total([19.99, 5.01, 0.1])).toBe(25.1)
})

test("nothing costs nothing", () => {
  expect(total([])).toBe(0)
})
