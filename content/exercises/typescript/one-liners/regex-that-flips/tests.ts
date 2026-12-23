test("digits are an id", () => {
  expect(isNumericId("42")).toBe(true)
})

test("asking twice gives the same answer", () => {
  expect([isNumericId("42"), isNumericId("42"), isNumericId("42")]).toEqual([true, true, true])
})

test("two different ids in a row", () => {
  expect([isNumericId("12"), isNumericId("34")]).toEqual([true, true])
})

test("letters are not an id", () => {
  expect(isNumericId("4a")).toBe(false)
})
