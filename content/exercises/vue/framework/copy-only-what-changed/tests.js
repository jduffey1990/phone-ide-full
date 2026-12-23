function deepFreeze(value) {
  if (value && typeof value === "object") {
    Object.values(value).forEach(deepFreeze)
    Object.freeze(value)
  }
  return value
}

function start() {
  return deepFreeze({
    items: [
      { id: 1, name: "Socks", qty: 1 },
      { id: 2, name: "Map", qty: 1 },
    ],
    coupon: "TRAIL10",
  })
}

test("sets the quantity", () => {
  const next = cart(start(), { type: "setQty", id: 2, qty: 3 })
  expect(next.items[1]).toEqual({ id: 2, name: "Map", qty: 3 })
})

test("leaves the old state alone (it is frozen here)", () => {
  const before = start()
  cart(before, { type: "setQty", id: 2, qty: 3 })
  expect(before.items[1].qty).toBe(1)
})

test("the new state and its items array are new objects", () => {
  const before = start()
  const next = cart(before, { type: "setQty", id: 2, qty: 3 })
  expect(next === before).toBe(false)
  expect(next.items === before.items).toBe(false)
})

test("an item that did not change is the same object as before", () => {
  const before = start()
  const next = cart(before, { type: "setQty", id: 2, qty: 3 })
  expect(next.items[0]).toBe(before.items[0])
})

test("other parts of the state carry over", () => {
  const next = cart(start(), { type: "setQty", id: 2, qty: 3 })
  expect(next.coupon).toBe("TRAIL10")
})

test("an unknown action returns the same state", () => {
  const before = start()
  expect(cart(before, { type: "nope" })).toBe(before)
})
