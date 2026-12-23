test("no count gives the first item", () => {
  expect(first([7, 8, 9])).toBe(7)
})

test("no count on an empty list gives undefined", () => {
  expect(first([])).toBe(undefined)
})

test("a count gives an array of that many", () => {
  expect(first([7, 8, 9], 2)).toEqual([7, 8])
})

test("a count of 0 gives an empty array, not the first item", () => {
  expect(first([7, 8, 9], 0)).toEqual([])
})

test("a count larger than the list gives the whole list", () => {
  expect(first([7], 5)).toEqual([7])
})
