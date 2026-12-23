test("the first item for a key is kept", () => {
  const items = [
    { id: 1, v: "a" },
    { id: 2, v: "b" },
    { id: 1, v: "c" },
  ]
  expect(uniqueBy(items, (x) => x.id)).toEqual([
    { id: 1, v: "a" },
    { id: 2, v: "b" },
  ])
})

test("order of first appearance", () => {
  expect(uniqueBy(["bb", "a", "cc", "d"], (s) => s.length)).toEqual(["bb", "a"])
})

test("nothing in, nothing out", () => {
  expect(uniqueBy([], (x) => x)).toEqual([])
})
