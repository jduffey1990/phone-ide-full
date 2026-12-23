test("reads in fahrenheit", () => {
  expect(new Temperature(100).fahrenheit).toBe(212)
})

test("follows celsius when celsius changes", () => {
  const t = new Temperature(100)
  t.celsius = 0
  expect(t.fahrenheit).toBe(32)
})

test("writing fahrenheit updates celsius", () => {
  const t = new Temperature(0)
  t.fahrenheit = 212
  expect(t.celsius).toBeCloseTo(100)
})

test("only celsius is stored", () => {
  const t = new Temperature(20)
  t.fahrenheit = 50
  expect(Object.keys(t)).toEqual(["celsius"])
})
