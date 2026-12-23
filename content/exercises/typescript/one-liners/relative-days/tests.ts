test("a few days back", () => {
  expect(whenRelative(-3)).toBe("3 days ago")
})

test("one day back is yesterday", () => {
  expect(whenRelative(-1)).toBe("yesterday")
})

test("zero is today", () => {
  expect(whenRelative(0)).toBe("today")
})

test("one day ahead is tomorrow", () => {
  expect(whenRelative(1)).toBe("tomorrow")
})

test("a few days ahead", () => {
  expect(whenRelative(2)).toBe("in 2 days")
})
