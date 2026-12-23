test("three names, in order", () => {
  expect(levelNames()).toEqual(["Low", "Mid", "High"])
})

test("no numbers sneak in, not even as strings", () => {
  expect(levelNames().some((name) => /^\d+$/.test(name))).toBe(false)
})
