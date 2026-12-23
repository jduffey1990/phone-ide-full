test("the password key is gone", () => {
  const result = publicUser({ id: 1, name: "Ada", password: "x" })
  expect(Object.keys(result)).toEqual(["id", "name"])
})

test("the original still has its password", () => {
  const user = { id: 1, name: "Ada", password: "x" }
  publicUser(user)
  expect(user.password).toBe("x")
})

test("everything else is kept", () => {
  expect(publicUser({ id: 2, name: "Lin", role: "admin", password: "y" })).toEqual({ id: 2, name: "Lin", role: "admin" })
})
