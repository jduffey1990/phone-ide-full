const double = (n) => n * 2
const inc = (n) => n + 1

test("runs first to last", () => {
  expect(pipe(double, inc)(5)).toBe(11)
})

test("order matters", () => {
  expect(pipe(inc, double)(5)).toBe(12)
})

test("no functions returns the input", () => {
  expect(pipe()(7)).toBe(7)
})
