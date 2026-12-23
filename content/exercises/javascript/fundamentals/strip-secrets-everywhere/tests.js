test("top-level secrets are left out", () => {
  expect(toWire({ name: "a", password: "p" })).toBe('{"name":"a"}')
})

test("nested secrets are left out", () => {
  expect(toWire({ name: "a", auth: { token: "t", scope: "r" } })).toBe('{"name":"a","auth":{"scope":"r"}}')
})

test("secrets inside arrays of objects are left out", () => {
  expect(toWire({ users: [{ id: 1, password: "p" }] })).toBe('{"users":[{"id":1}]}')
})

test("the word itself as a value is fine", () => {
  expect(toWire({ hint: "password" })).toBe('{"hint":"password"}')
})

test("the input is not changed", () => {
  const value = { auth: { token: "t" } }
  toWire(value)
  expect(value.auth.token).toBe("t")
})
