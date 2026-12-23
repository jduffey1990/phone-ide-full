test("the two items trade places", () => {
  expect(swap(["a", "b", "c"], 0, 2)).toEqual(["c", "b", "a"])
})

test("it is the same array, changed in place", () => {
  const items = [1, 2, 3]
  const out = swap(items, 0, 1)
  expect(out).toBe(items)
  expect(items).toEqual([2, 1, 3])
})

test("swapping an item with itself changes nothing", () => {
  expect(swap([1, 2, 3], 1, 1)).toEqual([1, 2, 3])
})
