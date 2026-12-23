function clock() {
  let t = 0
  return { now: () => t, set: (ms: number) => void (t = ms) }
}

test("the first call runs, even at time 0", () => {
  const c = clock()
  const runs: number[] = []
  throttle(() => runs.push(c.now()), 100, c.now)()
  expect(runs).toEqual([0])
})

test("calls inside the interval are dropped", () => {
  const c = clock()
  const runs: number[] = []
  const f = throttle(() => runs.push(c.now()), 100, c.now)
  for (const t of [0, 30, 60, 90]) {
    c.set(t)
    f()
  }
  expect(runs).toEqual([0])
})

test("a steady stream runs about once per interval", () => {
  const c = clock()
  const runs: number[] = []
  const f = throttle(() => runs.push(c.now()), 100, c.now)
  for (let t = 0; t <= 270; t += 30) {
    c.set(t)
    f()
  }
  expect(runs).toEqual([0, 120, 240])
})

test("exactly one interval later counts as passed", () => {
  const c = clock()
  const runs: number[] = []
  const f = throttle(() => runs.push(c.now()), 100, c.now)
  f()
  c.set(100)
  f()
  expect(runs).toEqual([0, 100])
})

test("arguments go through", () => {
  const c = clock()
  const seen: string[] = []
  throttle((s: string) => seen.push(s), 100, c.now)("x")
  expect(seen).toEqual(["x"])
})
