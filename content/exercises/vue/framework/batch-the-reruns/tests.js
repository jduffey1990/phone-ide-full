test("nothing runs before the current code finishes", async () => {
  let runs = 0
  queueJob(() => runs++)
  expect(runs).toBe(0)
  await nextTick()
  expect(runs).toBe(1)
})

test("a job queued three times runs once", async () => {
  let runs = 0
  const render = () => runs++
  queueJob(render)
  queueJob(render)
  queueJob(render)
  await nextTick()
  expect(runs).toBe(1)
})

test("jobs run in the order first queued", async () => {
  const seen = []
  const a = () => seen.push("a")
  const b = () => seen.push("b")
  queueJob(a)
  queueJob(b)
  queueJob(a)
  await nextTick()
  expect(seen).toEqual(["a", "b"])
})

test("a job queued by a running job also runs", async () => {
  const seen = []
  const child = () => seen.push("child")
  queueJob(() => {
    seen.push("parent")
    queueJob(child)
  })
  await nextTick()
  expect(seen).toEqual(["parent", "child"])
})

test("a job that already ran is not run again by a later flush", async () => {
  const seen = []
  queueJob(() => seen.push("first"))
  await nextTick()
  queueJob(() => seen.push("second"))
  await nextTick()
  expect(seen).toEqual(["first", "second"])
})

test("after it ran, queueing the same job runs it again", async () => {
  let runs = 0
  const render = () => runs++
  queueJob(render)
  await nextTick()
  queueJob(render)
  await nextTick()
  expect(runs).toBe(2)
})
