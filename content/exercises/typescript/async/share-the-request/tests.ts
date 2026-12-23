// A fake load that counts calls per key. Keys starting with 'bad' fail.
function fakeLoad() {
  const calls: string[] = []
  const load = async (key: string) => {
    calls.push(key)
    await Promise.resolve()
    if (key.startsWith("bad")) throw new Error(`no ${key}`)
    return `value of ${key}`
  }
  return { load, calls }
}

test("two calls at once for one key make one load", async () => {
  const { load, calls } = fakeLoad()
  const get = shareInFlight(load)
  const [a, b] = await Promise.all([get("u1"), get("u1")])
  expect([a, b]).toEqual(["value of u1", "value of u1"])
  expect(calls).toEqual(["u1"])
})

test("different keys load separately", async () => {
  const { load, calls } = fakeLoad()
  const get = shareInFlight(load)
  await Promise.all([get("u1"), get("u2")])
  expect(calls).toEqual(["u1", "u2"])
})

test("after a load settles, the next call loads again", async () => {
  const { load, calls } = fakeLoad()
  const get = shareInFlight(load)
  await get("u1")
  await get("u1")
  expect(calls).toEqual(["u1", "u1"])
})

test("a failure reaches every waiting caller and is not remembered", async () => {
  const { load, calls } = fakeLoad()
  const get = shareInFlight(load)
  const first = get("bad1")
  const second = get("bad1")
  await expect(first).rejects.toThrow("no bad1")
  await expect(second).rejects.toThrow("no bad1")
  await get("bad1").catch(() => {})
  expect(calls).toEqual(["bad1", "bad1"])
})
