test("a shorter last chunk", () => {
  expect(chunk([1, 2, 3, 4, 5], 2)).toEqual([[1, 2], [3, 4], [5]])
})

test("divides evenly", () => {
  expect(chunk([1, 2, 3, 4], 2)).toEqual([
    [1, 2],
    [3, 4],
  ])
})

test("size larger than the list", () => {
  expect(chunk([1, 2], 5)).toEqual([[1, 2]])
})

test("empty input, no chunks", () => {
  expect(chunk([], 3)).toEqual([])
})
