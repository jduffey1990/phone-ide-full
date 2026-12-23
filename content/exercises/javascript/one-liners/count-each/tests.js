test("counts repeats", () => {
  expect(countEach(["a", "b", "a"])).toEqual(
    new Map([
      ["a", 2],
      ["b", 1],
    ]),
  )
})

test("1 and \"1\" are counted apart", () => {
  const counts = countEach([1, "1", 1])
  expect([counts.get(1), counts.get("1")]).toEqual([2, 1])
})

test("nothing to count", () => {
  expect(countEach([]).size).toBe(0)
})
