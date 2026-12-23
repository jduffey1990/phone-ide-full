// An endless source that counts how many items were pulled and whether it was closed.
function source() {
  const log = { pulled: 0, closed: false }
  function* gen() {
    try {
      for (let i = 0; ; i++) {
        log.pulled++
        yield i
      }
    } finally {
      log.closed = true
    }
  }
  return { items: gen(), log }
}

test("the first three of an endless source", () => {
  expect(take(source().items, 3)).toEqual([0, 1, 2])
})

test("pulls exactly n, not one more", () => {
  const { items, log } = source()
  take(items, 3)
  expect(log.pulled).toBe(3)
})

test("taking 0 pulls nothing", () => {
  const { items, log } = source()
  expect(take(items, 0)).toEqual([])
  expect(log.pulled).toBe(0)
})

test("a short array gives what it has", () => {
  expect(take([1, 2], 5)).toEqual([1, 2])
})

test("the source is closed when take stops early", () => {
  const { items, log } = source()
  take(items, 2)
  expect(log.closed).toBe(true)
})
