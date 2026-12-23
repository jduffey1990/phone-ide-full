test("counts up by one", () => {
  expect(range(0, 5)).toEqual([0, 1, 2, 3, 4])
})

test("a step that does not land on end", () => {
  expect(range(0, 10, 3)).toEqual([0, 3, 6, 9])
})

test("counts down", () => {
  expect(range(5, 0, -2)).toEqual([5, 3, 1])
})

test("the wrong direction is empty", () => {
  expect(range(5, 0)).toEqual([])
})

test("start equals end is empty", () => {
  expect(range(3, 3)).toEqual([])
})
