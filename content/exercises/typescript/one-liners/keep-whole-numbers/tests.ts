test("digits become numbers, words are dropped", () => {
  expect(wholeNumbers(["3", "x", "12"])).toEqual([3, 12])
})

test("0 is a real number and stays", () => {
  expect(wholeNumbers(["0", "5"])).toEqual([0, 5])
})

test("an empty input is dropped, not turned into 0", () => {
  expect(wholeNumbers(["", "7"])).toEqual([7])
})

test("decimals and exponents are not plain digits", () => {
  expect(wholeNumbers(["4.5", "1e3", "9"])).toEqual([9])
})

test("the full example", () => {
  expect(wholeNumbers(["3", "x", "0", "", "4.5", "1e3", "12"])).toEqual([3, 0, 12])
})
