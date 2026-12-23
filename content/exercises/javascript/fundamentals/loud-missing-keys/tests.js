test("present keys read normally", () => {
  expect(strict({ port: 80 }).port).toBe(80)
})

test("a missing key throws and names the key", () => {
  const config = strict({ port: 80 })
  expect(() => config.prot).toThrow("prot")
})

test("a key holding undefined is not missing", () => {
  expect(strict({ tls: undefined }).tls).toBe(undefined)
})

test("inherited methods still work", () => {
  expect(strict({ port: 80 }).hasOwnProperty("port")).toBe(true)
})

test("writes go through to the original", () => {
  const raw = { port: 80 }
  const config = strict(raw)
  config.port = 81
  expect(raw.port).toBe(81)
})
