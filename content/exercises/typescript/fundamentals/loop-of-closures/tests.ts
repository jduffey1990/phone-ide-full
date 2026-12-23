test("the first getter returns 0", () => {
  expect(makeGetters(3)[0]()).toBe(0)
})

test("each getter returns its own index", () => {
  expect(makeGetters(3).map((get) => get())).toEqual([0, 1, 2])
})

test("there are exactly n of them", () => {
  expect(makeGetters(4)).toHaveLength(4)
})
