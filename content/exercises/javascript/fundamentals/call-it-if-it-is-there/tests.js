test("calls the hook with the doc", () => {
  const seen = []
  expect(save({ id: 7 }, { onSave: (d) => seen.push(d.id) })).toBe(7)
  expect(seen).toEqual([7])
})

test("no hooks at all", () => {
  expect(save({ id: 1 })).toBe(1)
})

test("hooks is null", () => {
  expect(save({ id: 2 }, null)).toBe(2)
})

test("hooks without onSave", () => {
  expect(save({ id: 3 }, { onLoad() {} })).toBe(3)
})
