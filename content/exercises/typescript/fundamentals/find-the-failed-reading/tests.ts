test("a NaN in the middle is found", () => {
  expect(hasFailedReading([21.5, NaN, 22])).toBe(true)
})

test("NaN from a bad parse is found", () => {
  expect(hasFailedReading([Number("n/a")])).toBe(true)
})

test("all good readings", () => {
  expect(hasFailedReading([21.5, 22])).toBe(false)
})

test("a reading of 0 is not a failure", () => {
  expect(hasFailedReading([0, -0])).toBe(false)
})

test("no readings, no failures", () => {
  expect(hasFailedReading([])).toBe(false)
})
