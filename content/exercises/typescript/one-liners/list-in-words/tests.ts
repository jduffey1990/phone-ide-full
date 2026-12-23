test("three names get commas and a final and", () => {
  expect(inWords(["ann", "bo", "cy"])).toBe("ann, bo, and cy")
})

test("two names take no comma", () => {
  expect(inWords(["ann", "bo"])).toBe("ann and bo")
})

test("one name is just the name", () => {
  expect(inWords(["ann"])).toBe("ann")
})

test("no names is an empty string", () => {
  expect(inWords([])).toBe("")
})
