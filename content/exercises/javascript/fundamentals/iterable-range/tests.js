test("spreads into an array", () => {
  expect([...new Range(1, 4)]).toEqual([1, 2, 3])
})

test("works in for...of", () => {
  let sum = 0
  for (const n of new Range(1, 5)) sum += n
  expect(sum).toBe(10)
})

test("can be iterated more than once", () => {
  const range = new Range(0, 3)
  expect([...range]).toEqual([0, 1, 2])
  expect([...range]).toEqual([0, 1, 2])
})

test("two loops over the same range at once do not interfere", () => {
  const range = new Range(0, 2)
  const pairs = []
  for (const a of range) for (const b of range) pairs.push([a, b])
  expect(pairs).toEqual([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1],
  ])
})

test("an empty range gives nothing", () => {
  expect(Array.from(new Range(5, 5))).toEqual([])
})
