test("every value is transformed, keys stay", () => {
  expect(mapValues({ a: 1, b: 2 }, (n) => n * 10)).toEqual({ a: 10, b: 20 })
})

test("fn also receives the key", () => {
  expect(mapValues({ x: 1, y: 2 }, (n, k) => `${k}=${n}`)).toEqual({ x: "x=1", y: "y=2" })
})

test("the input object does not change", () => {
  const prices = { tea: 3, cake: 5 }
  mapValues(prices, (n) => n * 2)
  expect(prices).toEqual({ tea: 3, cake: 5 })
})

test("returns a new object, not the input", () => {
  const prices = { tea: 3 }
  expect(mapValues(prices, (n) => n) === prices).toBe(false)
})

test("an empty object stays empty", () => {
  expect(mapValues({}, (n) => n)).toEqual({})
})
