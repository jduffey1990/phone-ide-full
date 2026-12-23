function fakeClock() {
  let now = 0
  let nextId = 1
  const pending = new Map()
  return {
    setTimeout(fn, ms) {
      const id = nextId++
      pending.set(id, { at: now + ms, fn })
      return id
    },
    clearTimeout(id) {
      pending.delete(id)
    },
    advance(ms) {
      now += ms
      const due = [...pending].filter(([, t]) => t.at <= now).sort((a, b) => a[1].at - b[1].at)
      for (const [id, t] of due) {
        pending.delete(id)
        t.fn()
      }
    },
  }
}

function recorder() {
  const calls = []
  const fn = (...args) => calls.push(args)
  return { fn, calls }
}

test("nothing happens until the quiet period is over", () => {
  const clock = fakeClock()
  const { fn, calls } = recorder()
  const search = debounce(fn, 300, clock)
  search("vue")
  clock.advance(299)
  expect(calls).toEqual([])
  clock.advance(1)
  expect(calls).toEqual([["vue"]])
})

test("a burst of typing makes one call with the last text", () => {
  const clock = fakeClock()
  const { fn, calls } = recorder()
  const search = debounce(fn, 300, clock)
  search("v")
  clock.advance(100)
  search("vu")
  clock.advance(100)
  search("vue")
  clock.advance(300)
  expect(calls).toEqual([["vue"]])
})

test("each keystroke restarts the wait", () => {
  const clock = fakeClock()
  const { fn, calls } = recorder()
  const search = debounce(fn, 300, clock)
  search("v")
  clock.advance(200)
  search("vu")
  clock.advance(200)
  expect(calls).toEqual([])
  clock.advance(100)
  expect(calls).toEqual([["vu"]])
})

test("two bursts with a pause between make two calls", () => {
  const clock = fakeClock()
  const { fn, calls } = recorder()
  const search = debounce(fn, 300, clock)
  search("vue")
  clock.advance(500)
  search("vite")
  clock.advance(300)
  expect(calls).toEqual([["vue"], ["vite"]])
})
