// An endless source of 1, 2, 3, ... that counts how many values were pulled from it.
function counting() {
  return {
    pulls: 0,
    *[Symbol.iterator]() {
      for (let i = 1; ; i++) {
        this.pulls++
        yield i
      }
    },
  }
}

test("the first three values", () => {
  expect([...take(3, counting())]).toEqual([1, 2, 3])
})

test("pulls exactly three, not four", () => {
  const source = counting()
  ;[...take(3, source)]
  expect(source.pulls).toBe(3)
})

test("take(0) pulls nothing", () => {
  const source = counting()
  expect([...take(0, source)]).toEqual([])
  expect(source.pulls).toBe(0)
})

test("a short source just ends early", () => {
  expect([...take(5, [1, 2])]).toEqual([1, 2])
})
