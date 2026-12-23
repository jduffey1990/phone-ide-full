test("equal lengths", () => {
  expect(zip([1, 2, 3], ["a", "b", "c"])).toEqual([
    [1, "a"],
    [2, "b"],
    [3, "c"],
  ])
})

test("the second list is shorter", () => {
  expect(zip([1, 2, 3], ["a"])).toEqual([[1, "a"]])
})

test("the first list is shorter", () => {
  expect(zip([1], ["a", "b"])).toEqual([[1, "a"]])
})
