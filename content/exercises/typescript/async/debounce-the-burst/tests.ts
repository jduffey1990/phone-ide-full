// A fake clock: timers fire only when the test calls advance(ms).
function fakeTimers() {
  let now = 0
  let nextId = 1
  const pending = new Map<number, { at: number; fn: () => void }>()
  return {
    setTimeout(fn: () => void, ms: number) {
      pending.set(nextId, { at: now + ms, fn })
      return nextId++
    },
    clearTimeout(id: number) {
      pending.delete(id)
    },
    advance(ms: number) {
      now += ms
      for (const [id, t] of [...pending].sort((a, b) => a[1].at - b[1].at)) {
        if (t.at <= now && pending.delete(id)) t.fn()
      }
    },
  }
}

test("nothing runs during the burst", () => {
  const timers = fakeTimers()
  const seen: string[] = []
  const search = debounce((q: string) => seen.push(q), 100, timers)
  search("h")
  timers.advance(50)
  search("he")
  timers.advance(50)
  search("hel")
  timers.advance(99)
  expect(seen).toEqual([])
})

test("runs once, wait ms after the last call, with the last arguments", () => {
  const timers = fakeTimers()
  const seen: string[] = []
  const search = debounce((q: string) => seen.push(q), 100, timers)
  search("h")
  timers.advance(50)
  search("he")
  timers.advance(50)
  search("hel")
  timers.advance(100)
  expect(seen).toEqual(["hel"])
})

test("two separate bursts run twice", () => {
  const timers = fakeTimers()
  const seen: string[] = []
  const save = debounce((n: number) => seen.push(String(n)), 100, timers)
  save(1)
  save(2)
  timers.advance(100)
  save(3)
  timers.advance(100)
  expect(seen).toEqual(["2", "3"])
})
