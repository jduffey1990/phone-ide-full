test("all ok gives every value in order", () => {
  expect(all([{ ok: true, value: 1 }, { ok: true, value: 2 }])).toEqual({ ok: true, value: [1, 2] })
})

test("the first failure wins", () => {
  const out = all([{ ok: true, value: 1 }, { ok: false, error: "bad" }, { ok: false, error: "worse" }])
  expect(out).toEqual({ ok: false, error: "bad" })
})

test("the failure comes back as the same object", () => {
  const failure = { ok: false as const, error: "bad" }
  expect(all([{ ok: true, value: 1 }, failure])).toBe(failure)
})

test("no results is ok with no values", () => {
  expect(all([])).toEqual({ ok: true, value: [] })
})
