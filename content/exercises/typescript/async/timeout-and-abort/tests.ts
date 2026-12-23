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

test("a fast task's result comes through", async () => {
  const timers = fakeTimers()
  expect(await withTimeout(async () => "done", 100, timers)).toBe("done")
})

test("a fast task leaves no timer behind", async () => {
  const timers = fakeTimers()
  await withTimeout(async () => "done", 100, timers)
  expect(timers.pending()).toBe(0)
})

test("a slow task times out", async () => {
  const timers = fakeTimers()
  const p = withTimeout(() => new Promise(() => {}), 100, timers)
  await Promise.resolve()
  timers.advance(100)
  await expect(p).rejects.toThrow("timed out after 100ms")
})

test("on timeout the task's signal is aborted", async () => {
  const timers = fakeTimers()
  let seen: AbortSignal | undefined
  const p = withTimeout((signal) => {
    seen = signal
    return new Promise(() => {})
  }, 50, timers)
  await Promise.resolve()
  timers.advance(50)
  await p.catch(() => {})
  expect(seen?.aborted).toBe(true)
})

test("a task's own failure comes through, and the timer is cleared", async () => {
  const timers = fakeTimers()
  await expect(withTimeout(async () => Promise.reject(new Error("boom")), 100, timers)).rejects.toThrow("boom")
  expect(timers.pending()).toBe(0)
})
