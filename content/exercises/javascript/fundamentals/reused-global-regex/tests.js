test("keeps every valid code", () => {
  expect(validCodes(["ABC123", "XYZ789", "abc123"])).toEqual(["ABC123", "XYZ789"])
})

test("three valid codes in a row", () => {
  expect(validCodes(["AAA111", "BBB222", "CCC333"])).toEqual(["AAA111", "BBB222", "CCC333"])
})

test("nothing valid", () => {
  expect(validCodes(["AB1234", ""])).toEqual([])
})
