test("two separate objects with the same x and y are one point", () => {
  expect(uniquePoints([{ x: 1, y: 2 }, { x: 0, y: 0 }, { x: 1, y: 2 }])).toEqual([
    { x: 1, y: 2 },
    { x: 0, y: 0 },
  ])
})

test("the first object of each is the one kept", () => {
  const first = { x: 3, y: 4 }
  const out = uniquePoints([first, { x: 3, y: 4 }])
  expect(out).toHaveLength(1)
  expect(out[0]).toBe(first)
})

test("x and y are not interchangeable", () => {
  expect(uniquePoints([{ x: 1, y: 2 }, { x: 2, y: 1 }])).toHaveLength(2)
})

test("multi-digit coordinates do not collide", () => {
  expect(uniquePoints([{ x: 1, y: 23 }, { x: 12, y: 3 }])).toHaveLength(2)
})
