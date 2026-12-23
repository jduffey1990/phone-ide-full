test("with a leading v", () => {
  expect(parseVersion("v1.22.3")).toEqual({ major: 1, minor: 22, patch: 3 })
})

test("without a v, and a pre-release suffix is ignored", () => {
  expect(parseVersion("2.0.10-beta.2")).toEqual({ major: 2, minor: 0, patch: 10 })
})

test("the parts are numbers", () => {
  expect(parseVersion("1.22.3").minor).toBe(22)
})

test("too few parts is not a version", () => {
  expect(parseVersion("1.2")).toBe(null)
})

test("a version must be at the start", () => {
  expect(parseVersion("x1.2.3")).toBe(null)
})
