const add3 = curry((a, b, c) => a + b + c)

test("one at a time", () => {
  expect(add3(1)(2)(3)).toBe(6)
})

test("in uneven groups", () => {
  expect([add3(1, 2)(3), add3(1)(2, 3)]).toEqual([6, 6])
})

test("all at once", () => {
  expect(add3(1, 2, 3)).toBe(6)
})

test("a partial application can be reused", () => {
  const add1 = add3(1)
  expect([add1(2)(3), add1(10)(20)]).toEqual([6, 31])
})
