test("Denver is still on the previous evening", () => {
  expect(localDay("2024-07-01T02:00:00Z", "America/Denver")).toBe("2024-06-30")
})

test("Tokyo is already on the same day", () => {
  expect(localDay("2024-07-01T02:00:00Z", "Asia/Tokyo")).toBe("2024-07-01")
})

test("Tokyo crosses into the new year first", () => {
  expect(localDay("2024-12-31T23:30:00Z", "Asia/Tokyo")).toBe("2025-01-01")
})

test("an offset in the input is honored", () => {
  expect(localDay("2024-03-10T23:00:00-07:00", "UTC")).toBe("2024-03-11")
})
