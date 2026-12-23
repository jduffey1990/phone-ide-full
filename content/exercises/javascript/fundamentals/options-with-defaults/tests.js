test("no options at all", () => {
  expect(connect()).toBe("localhost:5432")
})

test("only a port", () => {
  expect(connect({ port: 6000 })).toBe("localhost:6000")
})

test("port 0 is a real port", () => {
  expect(connect({ port: 0 })).toBe("localhost:0")
})

test("both given", () => {
  expect(connect({ host: "db", port: 1 })).toBe("db:1")
})
