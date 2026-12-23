test("works as a normal method call", () => {
  const c = new Counter()
  c.increment()
  expect(c.count).toBe(1)
})

test("works when passed as a callback", () => {
  const c = new Counter()
  ;[1, 2, 3].forEach(c.increment)
  expect(c.count).toBe(3)
})

test("works when pulled off into a variable", () => {
  const c = new Counter()
  const { increment } = c
  increment()
  expect(c.count).toBe(1)
})

test("two counters stay separate", () => {
  const a = new Counter()
  const b = new Counter()
  a.increment()
  expect([a.count, b.count]).toEqual([1, 0])
})
