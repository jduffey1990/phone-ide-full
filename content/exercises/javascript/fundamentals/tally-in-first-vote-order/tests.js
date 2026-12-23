test("first-vote order, even for ids that look like numbers", () => {
  expect(tally(["30", "4", "30", "b7", "100"])).toEqual([
    ["30", 2],
    ["4", 1],
    ["b7", 1],
    ["100", 1],
  ])
})

test("named ids keep their order", () => {
  expect(tally(["kim", "al", "kim"])).toEqual([
    ["kim", 2],
    ["al", 1],
  ])
})

test("no votes, no pairs", () => {
  expect(tally([])).toEqual([])
})
