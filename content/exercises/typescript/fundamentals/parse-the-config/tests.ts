test("a good config comes back typed", () => {
  expect(parseConfig({ host: "db", port: 5432, debug: true })).toEqual({ host: "db", port: 5432, debug: true })
})

test("debug defaults to false", () => {
  expect(parseConfig({ host: "db", port: 5432 })).toEqual({ host: "db", port: 5432, debug: false })
})

test("extra fields are left behind", () => {
  const out = parseConfig({ host: "db", port: 1, debug: false, password: "hunter2" })
  expect(Object.keys(out).sort()).toEqual(["debug", "host", "port"])
})

test("a port written as a string is rejected", () => {
  expect(() => parseConfig({ host: "db", port: "5432" })).toThrow("port")
})

test("a missing host is rejected", () => {
  expect(() => parseConfig({ port: 5432 })).toThrow("host")
})

test("debug as the string 'false' is rejected", () => {
  expect(() => parseConfig({ host: "db", port: 1, debug: "false" })).toThrow("debug")
})

test("null is not a config", () => {
  expect(() => parseConfig(null)).toThrow("object")
})
