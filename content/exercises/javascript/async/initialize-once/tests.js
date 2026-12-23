// A fake init that takes a few microtask turns; fails on the calls listed in `failOn`.
function fakeInit(failOn = []) {
  const init = async () => {
    init.calls++
    const call = init.calls
    for (let i = 0; i < 3; i++) await null
    if (failOn.includes(call)) throw new Error(`init ${call} failed`)
    return { connection: call }
  }
  init.calls = 0
  return init
}

test("callers at the same time share one run", async () => {
  const init = fakeInit()
  const connect = once(init)
  const [a, b] = await Promise.all([connect(), connect()])
  expect(init.calls).toBe(1)
  expect(a === b).toBe(true)
})

test("later callers get the same result without running it again", async () => {
  const init = fakeInit()
  const connect = once(init)
  const first = await connect()
  expect(await connect()).toBe(first)
  expect(init.calls).toBe(1)
})

test("a failure reaches everyone who was waiting", async () => {
  const connect = once(fakeInit([1]))
  const results = await Promise.allSettled([connect(), connect()])
  expect(results.map((r) => r.status)).toEqual(["rejected", "rejected"])
})

test("after a failure, the next call tries again", async () => {
  const init = fakeInit([1])
  const connect = once(init)
  await connect().catch(() => {})
  expect(await connect()).toEqual({ connection: 2 })
})
