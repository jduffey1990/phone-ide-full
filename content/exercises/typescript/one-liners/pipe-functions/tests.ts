const add1 = (n: number) => n + 1
const double = (n: number) => n * 2

test("runs first to last: (3 + 1) * 2", () => {
  expect(pipe([add1, double])(3)).toBe(8)
})

test("order matters: (3 * 2) + 1", () => {
  expect(pipe([double, add1])(3)).toBe(7)
})

test("no functions gives the input back", () => {
  expect(pipe<number>([])(3)).toBe(3)
})

test("the same pipeline can be used twice", () => {
  const p = pipe([add1, add1, double])
  expect(p(1)).toBe(6)
  expect(p(1)).toBe(6)
})

test("works on strings too", () => {
  const shout = pipe([(s: string) => s.trim(), (s: string) => s.toUpperCase(), (s: string) => s + "!"])
  expect(shout("  hi ")).toBe("HI!")
})
