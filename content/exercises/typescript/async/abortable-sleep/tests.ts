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
    pending: () => pending.size,
  }
}

test("resolves once the time has passed", async () => {
  const timers = fakeTimers()
  let done = false
  const p = sleep(100, new AbortController().signal, timers).then(() => (done = true))
  timers.advance(100)
  await p
  expect(done).toBe(true)
})

test("aborting mid-sleep rejects with the reason", async () => {
  const timers = fakeTimers()
  const controller = new AbortController()
  const p = sleep(100, controller.signal, timers)
  p.catch(() => {})
  controller.abort(new Error("user left"))
  timers.advance(100)
  await expect(p).rejects.toThrow("user left")
})

test("aborting mid-sleep clears the timer", async () => {
  const timers = fakeTimers()
  const controller = new AbortController()
  const p = sleep(100, controller.signal, timers)
  p.catch(() => {})
  controller.abort(new Error("user left"))
  const left = timers.pending()
  timers.advance(100)
  await p.catch(() => {})
  expect(left).toBe(0)
})

test("an already aborted signal rejects without starting a timer", async () => {
  const timers = fakeTimers()
  const controller = new AbortController()
  controller.abort(new Error("too late"))
  const p = sleep(100, controller.signal, timers)
  p.catch(() => {})
  const left = timers.pending()
  timers.advance(100)
  await expect(p).rejects.toThrow("too late")
  expect(left).toBe(0)
})
