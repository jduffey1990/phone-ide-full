test("an own property is found", () => {
  expect(hasOwn({ a: 1 }, "a")).toBe(true)
})

test("an inherited property is not own", () => {
  expect(hasOwn({ a: 1 }, "toString")).toBe(false)
})

test("works on an object with no prototype", () => {
  expect(hasOwn(Object.create(null), "a")).toBe(false)
})

test("is not fooled by an object's own hasOwnProperty", () => {
  expect(hasOwn({ hasOwnProperty: () => true }, "x")).toBe(false)
})
