test("three indices", () => {
  expect(indices(3)).toEqual([0, 1, 2])
})

test("every slot holds a real element", () => {
  expect(Object.keys(indices(3))).toEqual(["0", "1", "2"])
})

test("zero gives an empty array", () => {
  expect(indices(0)).toEqual([])
})
