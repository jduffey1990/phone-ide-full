test("null and undefined fields are gone, not just set to undefined", () => {
  const out = compact({ name: "ann", nick: null, email: undefined })
  expect(Object.keys(out)).toEqual(["name"])
})

test("0, empty string and false are real values", () => {
  expect(compact({ age: 0, bio: "", admin: false })).toEqual({ age: 0, bio: "", admin: false })
})

test("the full example", () => {
  const out = compact({ name: "ann", nick: null, age: 0, bio: "", admin: false, email: undefined })
  expect(Object.keys(out)).toEqual(["name", "age", "bio", "admin"])
})

test("the input does not change", () => {
  const patch = { a: null, b: 1 }
  compact(patch)
  expect(Object.keys(patch)).toEqual(["a", "b"])
})
