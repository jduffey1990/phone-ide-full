test("under a thousand stays as is", () => {
  expect(shortCount(999)).toBe("999")
})

test("an exact thousand has no trailing .0", () => {
  expect(shortCount(1000)).toBe("1K")
})

test("one decimal when it adds something", () => {
  expect(shortCount(1200)).toBe("1.2K")
})

test("two-digit thousands drop the decimal", () => {
  expect(shortCount(15300)).toBe("15K")
})

test("millions get their own unit", () => {
  expect(shortCount(1500000)).toBe("1.5M")
})
