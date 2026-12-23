test("adds up every item", () => {
  expect(countAll([1, 2, 3], makeCounter())).toBe(6)
})

test("the counter passed in is the one updated", () => {
  const counter = makeCounter()
  countAll([5, 5], counter)
  expect(counter.total).toBe(10)
})

test("two counters stay separate", () => {
  const a = makeCounter()
  const b = makeCounter()
  countAll([1], a)
  countAll([2, 3], b)
  expect([a.total, b.total]).toEqual([1, 5])
})
