test("February in a leap year", () => {
  expect(daysInMonth(2024, 2)).toBe(29)
})

test("February in a common year", () => {
  expect(daysInMonth(2023, 2)).toBe(28)
})

test("December", () => {
  expect(daysInMonth(2024, 12)).toBe(31)
})

test("April", () => {
  expect(daysInMonth(2024, 4)).toBe(30)
})

test("century years: 1900 is not a leap year, 2000 is", () => {
  expect([daysInMonth(1900, 2), daysInMonth(2000, 2)]).toEqual([28, 29])
})
