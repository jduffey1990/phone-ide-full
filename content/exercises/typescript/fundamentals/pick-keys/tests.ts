type User = { id: number; name: string; email?: string }

test("only the listed keys", () => {
  const user: User = { id: 1, name: "ann", email: "a@x" }
  expect(pick(user, ["id", "name"])).toEqual({ id: 1, name: "ann" })
})

test("a listed key the object lacks does not appear", () => {
  const user: User = { id: 1, name: "ann" }
  expect(Object.keys(pick(user, ["id", "email"]))).toEqual(["id"])
})

test("a key explicitly set to undefined is kept, it exists", () => {
  const user: User = { id: 1, name: "ann", email: undefined }
  expect(Object.keys(pick(user, ["email"]))).toEqual(["email"])
})

test("a name inherited from Object.prototype is not copied", () => {
  const user: User = { id: 1, name: "ann" }
  expect(Object.keys(pick(user, ["id", "toString" as keyof User]))).toEqual(["id"])
})

test("a new object, the input unchanged", () => {
  const user: User = { id: 1, name: "ann" }
  const out = pick(user, ["id"])
  expect(out === (user as object)).toBe(false)
  expect(Object.keys(user)).toEqual(["id", "name"])
})
