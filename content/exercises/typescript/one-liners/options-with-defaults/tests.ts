test("no options at all", () => {
  expect(address()).toBe("localhost:5432")
})

test("only a port", () => {
  expect(address({ port: 6543 })).toBe("localhost:6543")
})

test("port 0 is a real port", () => {
  expect(address({ host: "db", port: 0 })).toBe("db:0")
})

test("an explicit undefined still gets the default", () => {
  expect(address({ host: undefined, port: 1 })).toBe("localhost:1")
})
