test("a real role comes back", () => {
  expect(parseRole("editor")).toBe("editor")
})

test("every role is accepted", () => {
  expect(["admin", "editor", "viewer"].map(parseRole)).toEqual(["admin", "editor", "viewer"])
})

test("a key of the object is not a role", () => {
  expect(() => parseRole("Admin")).toThrow()
})

test("a name inherited from Object.prototype is not a role", () => {
  expect(() => parseRole("toString")).toThrow()
})

test("empty text is not a role", () => {
  expect(() => parseRole("")).toThrow()
})
