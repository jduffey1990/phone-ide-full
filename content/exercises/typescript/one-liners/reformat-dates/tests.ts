test("one date is rewritten", () => {
  expect(usDates("due 2024-03-10")).toBe("due 03/10/2024")
})

test("every date is rewritten, not just the first", () => {
  expect(usDates("due 2024-03-10, paid 2024-04-01")).toBe("due 03/10/2024, paid 04/01/2024")
})

test("text with no date is unchanged", () => {
  expect(usDates("no dates here")).toBe("no dates here")
})

test("a date at the very start and end", () => {
  expect(usDates("2023-12-31 to 2024-01-01")).toBe("12/31/2023 to 01/01/2024")
})
