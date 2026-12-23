// A fake fetch that takes a few microtask turns; urls containing "bad" fail.
function fakeFetch() {
  const calls = []
  const fetchFn = async (url) => {
    calls.push(url)
    for (let i = 0; i < 3; i++) await null
    if (url.includes("bad")) throw new Error(`failed ${url}`)
    return `body of ${url} #${calls.length}`
  }
  return { calls, fetchFn }
}

test("overlapping calls for one key share a single fetch", async () => {
  const { calls, fetchFn } = fakeFetch()
  const get = dedupe(fetchFn)
  const [a, b] = await Promise.all([get("/me"), get("/me")])
  expect(calls).toEqual(["/me"])
  expect(a).toBe(b)
})

test("different keys fetch separately", async () => {
  const { calls, fetchFn } = fakeFetch()
  const get = dedupe(fetchFn)
  await Promise.all([get("/a"), get("/b")])
  expect(calls).toEqual(["/a", "/b"])
})

test("once settled, the next call fetches fresh", async () => {
  const { calls, fetchFn } = fakeFetch()
  const get = dedupe(fetchFn)
  await get("/me")
  expect(await get("/me")).toBe("body of /me #2")
  expect(calls).toEqual(["/me", "/me"])
})

test("a failure is shared, then forgotten", async () => {
  const { calls, fetchFn } = fakeFetch()
  const get = dedupe(fetchFn)
  const results = await Promise.allSettled([get("/bad"), get("/bad")])
  expect(results.map((r) => r.status)).toEqual(["rejected", "rejected"])
  await get("/bad").catch(() => {})
  expect(calls).toEqual(["/bad", "/bad"])
})
