test("a good id comes back as the same plain string", () => {
  const id = toUserId("u_ab12cd")
  expect(id).toBe("u_ab12cd")
  expect(typeof id).toBe("string")
})

test("uppercase is rejected", () => {
  expect(() => toUserId("u_AB12CD")).toThrow()
})

test("one character too many is rejected", () => {
  expect(() => toUserId("u_ab12cd7")).toThrow()
})

test("junk in front is rejected", () => {
  expect(() => toUserId("xu_ab12cd")).toThrow()
})

test("a leading space is rejected", () => {
  expect(() => toUserId(" u_ab12cd")).toThrow()
})
