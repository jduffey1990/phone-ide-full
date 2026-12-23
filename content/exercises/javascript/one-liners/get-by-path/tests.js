const data = { user: { tags: ["a", "b"], score: 0, active: false, nickname: null } }

test("reads a nested value through an array", () => {
  expect(getPath(data, "user.tags.1", "?")).toBe("b")
})

test("a missing middle step gives the fallback", () => {
  expect(getPath(data, "user.address.city", "?")).toBe("?")
})

test("0 and false are real values", () => {
  expect([getPath(data, "user.score", 9), getPath(data, "user.active", true)]).toEqual([0, false])
})

test("null is a real value too", () => {
  expect(getPath(data, "user.nickname", "anon")).toBe(null)
})
