const ids = (ts: { id: number }[]) => ts.map((t) => t.id)

test("high, medium, low", () => {
  const out = byPriority([
    { id: 1, priority: "low" },
    { id: 2, priority: "high" },
    { id: 3, priority: "medium" },
  ])
  expect(ids(out)).toEqual([2, 3, 1])
})

test("high outranks an unknown priority", () => {
  const out = byPriority([
    { id: 1, priority: "someday" },
    { id: 2, priority: "high" },
  ])
  expect(ids(out)).toEqual([2, 1])
})

test("unknown priorities go last", () => {
  const out = byPriority([
    { id: 1, priority: "urgent?" },
    { id: 2, priority: "low" },
    { id: 3, priority: "medium" },
  ])
  expect(ids(out)).toEqual([3, 2, 1])
})

test("ties keep their original order", () => {
  const out = byPriority([
    { id: 5, priority: "low" },
    { id: 4, priority: "high" },
    { id: 3, priority: "low" },
    { id: 2, priority: "high" },
  ])
  expect(ids(out)).toEqual([4, 2, 5, 3])
})

test("the input does not change", () => {
  const input = [
    { id: 1, priority: "low" },
    { id: 2, priority: "high" },
  ]
  byPriority(input)
  expect(ids(input)).toEqual([1, 2])
})
