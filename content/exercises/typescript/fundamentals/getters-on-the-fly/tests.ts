test("reads in Fahrenheit", () => {
  expect(new Temperature(100).fahrenheit).toBeCloseTo(212)
})

test("writing Fahrenheit updates Celsius", () => {
  const t = new Temperature(20)
  t.fahrenheit = 32
  expect(t.celsius).toBeCloseTo(0)
})

test("changing Celsius later shows up in Fahrenheit", () => {
  const t = new Temperature(0)
  t.celsius = -40
  expect(t.fahrenheit).toBeCloseTo(-40)
})

test("only celsius is stored on the object", () => {
  expect(Object.keys(new Temperature(5))).toEqual(["celsius"])
})
