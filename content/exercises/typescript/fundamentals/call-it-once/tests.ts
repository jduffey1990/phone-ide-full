test("returns the first result every time", () => {
  let n = 0
  const next = once(() => ++n)
  expect([next(), next(), next()]).toEqual([1, 1, 1])
})

test("later arguments are ignored", () => {
  const add = once((a: number, b: number) => a + b)
  add(1, 2)
  expect(add(10, 20)).toBe(3)
})

test("a function that returns nothing still runs only once", () => {
  let runs = 0
  const init = once(() => {
    runs++
  })
  init()
  init()
  init()
  expect(runs).toBe(1)
})

test("two wrappers do not share state", () => {
  const a = once(() => "a")
  const b = once(() => "b")
  expect([a(), b()]).toEqual(["a", "b"])
})
