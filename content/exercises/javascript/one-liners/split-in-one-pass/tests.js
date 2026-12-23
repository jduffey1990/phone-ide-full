test("evens and odds", () => {
  expect(partition([1, 2, 3, 4], (n) => n % 2 === 0)).toEqual([
    [2, 4],
    [1, 3],
  ])
})

test("the test runs once per item", () => {
  let calls = 0
  partition([1, 2, 3], () => (calls++, true))
  expect(calls).toBe(3)
})

test("empty input gives two empty lists", () => {
  expect(partition([], () => true)).toEqual([[], []])
})
