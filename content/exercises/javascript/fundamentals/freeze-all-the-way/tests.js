test("the top level is frozen", () => {
  const cfg = deepFreeze({ db: {} })
  expect(() => {
    cfg.db = null
  }).toThrow(TypeError)
})

test("a nested object is frozen", () => {
  const cfg = deepFreeze({ db: { hosts: ["a"] } })
  expect(() => {
    cfg.db.port = 1
  }).toThrow(TypeError)
})

test("a nested array is frozen", () => {
  const cfg = deepFreeze({ db: { hosts: ["a"] } })
  expect(() => cfg.db.hosts.push("b")).toThrow(TypeError)
  expect(cfg.db.hosts).toEqual(["a"])
})

test("null values and primitives are fine", () => {
  const cfg = { a: null, b: 1, c: "x" }
  expect(deepFreeze(cfg)).toBe(cfg)
})
