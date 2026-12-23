test("one row per sku, flat, in order", () => {
  expect(rows([{ id: 1, skus: ["a", "b"] }, { id: 3, skus: ["c"] }])).toEqual([
    { orderId: 1, sku: "a" },
    { orderId: 1, sku: "b" },
    { orderId: 3, sku: "c" },
  ])
})

test("an order with no skus adds no rows", () => {
  expect(rows([{ id: 2, skus: [] }, { id: 4, skus: ["d"] }])).toEqual([{ orderId: 4, sku: "d" }])
})

test("no orders, no rows", () => {
  expect(rows([])).toEqual([])
})
