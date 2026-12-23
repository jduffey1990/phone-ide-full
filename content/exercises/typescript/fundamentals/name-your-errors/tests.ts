test("String(err) shows the class name and message", () => {
  expect(String(new NotFoundError("user 7"))).toBe("NotFoundError: user 7 not found")
})

test("status is 404", () => {
  expect(new NotFoundError("x").status).toBe(404)
})

test("still an Error and a NotFoundError", () => {
  const e = new NotFoundError("x")
  expect(e instanceof NotFoundError && e instanceof Error).toBe(true)
})

test("can be caught by class", () => {
  expect(() => {
    throw new NotFoundError("order 9")
  }).toThrow(NotFoundError)
})
