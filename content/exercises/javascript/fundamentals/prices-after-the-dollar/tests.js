test("prices, not other numbers", () => {
  expect(prices("Lunch $12.50, tip $3, table 7")).toEqual([12.5, 3])
})

test("back to back", () => {
  expect(prices("$5$6")).toEqual([5, 6])
})

test("no prices at all", () => {
  expect(prices("table 7, seat 2")).toEqual([])
})
