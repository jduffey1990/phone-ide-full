test("small ids", () => {
  expect(nextId("41")).toBe("42")
})

test("just past 2^53", () => {
  expect(nextId("9007199254740993")).toBe("9007199254740994")
})

test("a 20 digit id", () => {
  expect(nextId("99999999999999999999")).toBe("100000000000000000000")
})
