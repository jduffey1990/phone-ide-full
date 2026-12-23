function makeConfig() {
  return { port: 80, db: { host: "db", replicas: ["a"] } }
}

test("returns the same object", () => {
  const config = makeConfig()
  expect(deepFreeze(config)).toBe(config)
})

test("the top level is frozen", () => {
  const config = deepFreeze(makeConfig())
  expect(() => {
    config.port = 1
  }).toThrow(TypeError)
})

test("a nested object is frozen", () => {
  const config = deepFreeze(makeConfig())
  expect(() => {
    config.db.host = "x"
  }).toThrow(TypeError)
})

test("a nested array is frozen", () => {
  const config = deepFreeze(makeConfig())
  expect(() => config.db.replicas.push("y")).toThrow(TypeError)
})

test("an object that points back at itself", () => {
  const node: { name: string; self?: unknown } = { name: "loop" }
  node.self = node
  expect(Object.isFrozen(deepFreeze(node))).toBe(true)
})
