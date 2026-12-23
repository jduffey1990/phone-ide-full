test("an array of strings", () => {
  expect(isTagList(["ts", "node"])).toBe(true)
})

test("an empty array is a valid tag list", () => {
  expect(isTagList([])).toBe(true)
})

test("one number in the array spoils it", () => {
  expect(isTagList(["ts", 3])).toBe(false)
})

test("a string is not a list of strings", () => {
  expect(isTagList("ts")).toBe(false)
})

test("an object with a length is not an array", () => {
  expect(isTagList({ length: 0 })).toBe(false)
})

test("null is not a list", () => {
  expect(isTagList(null)).toBe(false)
})
