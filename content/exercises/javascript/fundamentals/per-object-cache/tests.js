test("the right area", () => {
  expect(area({ width: 3, height: 4 })).toBe(12)
})

test("the same shape is computed once", () => {
  const shape = { width: 2, height: 5 }
  const before = computed
  area(shape)
  area(shape)
  area(shape)
  expect(computed - before).toBe(1)
})

test("an area of 0 is remembered too", () => {
  const line = { width: 0, height: 9 }
  const before = computed
  area(line)
  area(line)
  expect(computed - before).toBe(1)
})

test("two equal-looking shapes are two shapes", () => {
  const before = computed
  area({ width: 1, height: 1 })
  area({ width: 1, height: 1 })
  expect(computed - before).toBe(2)
})

test("the shape is not changed, even when frozen", () => {
  const shape = Object.freeze({ width: 2, height: 2 })
  expect(area(shape)).toBe(4)
  expect(Object.keys(shape)).toEqual(["width", "height"])
})
