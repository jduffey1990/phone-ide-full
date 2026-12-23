test("2024-03-10 is a Sunday", () => {
  expect(weekday("2024-03-10")).toBe("Sunday")
})

test("2000-01-01 is a Saturday", () => {
  expect(weekday("2000-01-01")).toBe("Saturday")
})

test("a leap day", () => {
  expect(weekday("2024-02-29")).toBe("Thursday")
})

test("the epoch", () => {
  expect(weekday("1970-01-01")).toBe("Thursday")
})
