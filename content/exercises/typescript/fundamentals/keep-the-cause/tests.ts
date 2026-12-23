function thrownBy(fn: () => unknown): any {
  try {
    fn()
  } catch (err) {
    return err
  }
  throw new Error("expected a throw")
}

test("good JSON parses", () => {
  expect(parseSettings("u1", '{"theme":"dark"}')).toEqual({ theme: "dark" })
})

test("the message is exactly the summary", () => {
  expect(thrownBy(() => parseSettings("u1", "{oops")).message).toBe("settings unavailable for u1")
})

test("the original SyntaxError is attached as is", () => {
  const err = thrownBy(() => parseSettings("u1", "{oops"))
  expect(err.cause instanceof SyntaxError).toBe(true)
})
