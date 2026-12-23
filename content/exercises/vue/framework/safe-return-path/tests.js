test("an in-app path with a query and hash comes back as is", () => {
  expect(safeRedirect("/orders?page=2#top")).toBe("/orders?page=2#top")
})

test("a missing or empty target goes home", () => {
  expect(safeRedirect(undefined)).toBe("/")
  expect(safeRedirect("")).toBe("/")
})

test("a full URL to another site goes home", () => {
  expect(safeRedirect("https://evil.example/login")).toBe("/")
})

test("a javascript: URL goes home", () => {
  expect(safeRedirect("javascript:alert(1)")).toBe("/")
})

test("//host is another site, not a path", () => {
  expect(safeRedirect("//evil.example/login")).toBe("/")
})

test("a backslash counts as a slash to the browser", () => {
  expect(safeRedirect("/\\evil.example")).toBe("/")
})

test("a tab inside the slashes is dropped by the browser", () => {
  expect(safeRedirect("/\t/evil.example")).toBe("/")
})
