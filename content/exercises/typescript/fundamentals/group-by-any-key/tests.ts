const byFirst = (w: string) => w[0]

test("ordinary keys group in input order", () => {
  expect(groupBy(["ant", "bee", "asp"], byFirst)).toEqual({ a: ["ant", "asp"], b: ["bee"] })
})

test("'constructor' is just another key", () => {
  const out = groupBy(["constructor", "x", "constructor"], (w) => w)
  expect(out["constructor"]).toEqual(["constructor", "constructor"])
})

test("'toString' is just another key", () => {
  expect(groupBy(["toString"], (w) => w)["toString"]).toEqual(["toString"])
})

test("'__proto__' becomes a real key", () => {
  const out = groupBy(["__proto__"], (w) => w)
  expect(Object.keys(out)).toEqual(["__proto__"])
})
