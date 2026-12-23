test("a saved volume comes back as is", () => {
  expect(volume(30)).toBe(30)
})

test("muted stays muted: 0 is a real volume", () => {
  expect(volume(0)).toBe(0)
})

test("nothing saved (undefined) falls back to 50", () => {
  expect(volume(undefined)).toBe(50)
})

test("nothing saved (null) falls back to 50", () => {
  expect(volume(null)).toBe(50)
})
