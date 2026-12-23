test("nested in an object", () => {
  expect(JSON.stringify({ total: new Money(1999n) })).toBe('{"total":"19.99"}')
})

test("inside an array", () => {
  expect(JSON.stringify([new Money(5n), new Money(100n)])).toBe('["0.05","1.00"]')
})

test("on its own", () => {
  expect(JSON.stringify(new Money(250n))).toBe('"2.50"')
})
