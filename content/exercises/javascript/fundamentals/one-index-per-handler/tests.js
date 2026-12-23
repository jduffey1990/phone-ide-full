test("each handler returns its own index", () => {
  expect(makeHandlers(3).map((h) => h())).toEqual([0, 1, 2])
})

test("a single handler returns 0", () => {
  expect(makeHandlers(1)[0]()).toBe(0)
})

test("n = 0 makes no handlers", () => {
  expect(makeHandlers(0)).toEqual([])
})
