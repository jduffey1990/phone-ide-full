test("10 sorts after 9", () => {
  expect(ascending([10, 9, 1, 100])).toEqual([1, 9, 10, 100])
})

test("negative numbers", () => {
  expect(ascending([-1, -2, 3])).toEqual([-2, -1, 3])
})

test("the input is left alone", () => {
  const nums = [3, 1, 2]
  ascending(nums)
  expect(nums).toEqual([3, 1, 2])
})
