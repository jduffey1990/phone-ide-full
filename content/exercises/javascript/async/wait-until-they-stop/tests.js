// Fake timers: nothing runs until advance(ms) moves the clock.
function fakeTimers() {
  let now = 0
  let nextId = 1
  const pending = new Map()
  return {
    setTimeout(callback, ms) {
      pending.set(nextId, { at: now + ms, callback })
      return nextId++
    },
    clearTimeout(id) {
      pending.delete(id)
    },
    advance(ms) {
      now += ms
      const due = [...pending].filter(([, t]) => t.at <= now).sort((a, b) => a[1].at - b[1].at)
      for (const [id, t] of due) {
        pending.delete(id)
        t.callback()
      }
    },
  }
}

function recorder() {
  const calls = []
  return { calls, fn: (...args) => calls.push(args) }
}

test("nothing runs before the wait is over", () => {
  const timers = fakeTimers()
  const { calls, fn } = recorder()
  debounce(fn, 100, timers)("a")
  timers.advance(99)
  expect(calls).toEqual([])
})

test("a burst of calls runs once, with the latest arguments", () => {
  const timers = fakeTimers()
  const { calls, fn } = recorder()
  const search = debounce(fn, 100, timers)
  search("c")
  search("ca")
  search("cat")
  timers.advance(100)
  expect(calls).toEqual([["cat"]])
})

test("each call restarts the wait", () => {
  const timers = fakeTimers()
  const { calls, fn } = recorder()
  const search = debounce(fn, 100, timers)
  search("c")
  timers.advance(60)
  search("ca")
  timers.advance(60)
  expect(calls).toEqual([])
  timers.advance(40)
  expect(calls).toEqual([["ca"]])
})

test("a call after it ran starts a new wait", () => {
  const timers = fakeTimers()
  const { calls, fn } = recorder()
  const save = debounce(fn, 100, timers)
  save(1)
  timers.advance(100)
  save(2)
  timers.advance(100)
  expect(calls).toEqual([[1], [2]])
})
