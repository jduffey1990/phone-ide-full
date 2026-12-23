// A task that logs its start and end and takes `turns` event loop turns.
function task(log: string[], name: string, turns: number, fail = false) {
  return async () => {
    log.push(`start ${name}`)
    for (let i = 0; i < turns; i++) await Promise.resolve()
    log.push(`end ${name}`)
    if (fail) throw new Error(`${name} failed`)
    return name
  }
}

test("each task gets its own result", async () => {
  const q = createQueue()
  const log: string[] = []
  const results = await Promise.all([q.run(task(log, "a", 1)), q.run(task(log, "b", 1))])
  expect(results).toEqual(["a", "b"])
})

test("tasks never overlap, even a slow one queued first", async () => {
  const q = createQueue()
  const log: string[] = []
  await Promise.all([q.run(task(log, "slow", 5)), q.run(task(log, "fast", 1))])
  expect(log).toEqual(["start slow", "end slow", "start fast", "end fast"])
})

test("a failure rejects only that task's promise", async () => {
  const q = createQueue()
  const log: string[] = []
  const bad = q.run(task(log, "bad", 1, true))
  const good = q.run(task(log, "good", 1))
  await expect(bad).rejects.toThrow("bad failed")
  expect(await good).toBe("good")
})

test("the queue keeps going after a failure", async () => {
  const q = createQueue()
  const log: string[] = []
  await q.run(task(log, "bad", 1, true)).catch(() => {})
  expect(await q.run(task(log, "next", 1))).toBe("next")
})
