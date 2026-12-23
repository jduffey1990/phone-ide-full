const isEven = (n: number) => n % 2 === 0

test("passing first, failing second, each in order", () => {
  expect(partition([1, 2, 3, 4], isEven)).toEqual([[2, 4], [1, 3]])
})

test("the predicate runs once per item", () => {
  let calls = 0
  partition([1, 2, 3, 4, 5], (n) => {
    calls++
    return n > 2
  })
  expect(calls).toBe(5)
})

test("a predicate with side effects sees each item once", () => {
  const seen: string[] = []
  const [short] = partition(["a", "bb", "c"], (s) => {
    seen.push(s)
    return s.length === 1
  })
  expect(short).toEqual(["a", "c"])
  expect(seen).toEqual(["a", "bb", "c"])
})

test("nothing in, two empty lists out", () => {
  expect(partition([], isEven)).toEqual([[], []])
})
