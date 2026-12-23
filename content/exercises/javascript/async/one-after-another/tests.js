// Fake tasks that record how many are running at once.
function tracker() {
  const t = { running: 0, peak: 0, log: [] }
  t.task = (value, turns) => async () => {
    t.running++
    t.peak = Math.max(t.peak, t.running)
    t.log.push(`start ${value}`)
    for (let i = 0; i < turns; i++) await null
    t.running--
    t.log.push(`end ${value}`)
    return value
  }
  return t
}

test("results come back in task order", async () => {
  const t = tracker()
  expect(await runInOrder([t.task("a", 3), t.task("b", 1), t.task("c", 2)])).toEqual(["a", "b", "c"])
})

test("never more than one running", async () => {
  const t = tracker()
  await runInOrder([t.task("a", 3), t.task("b", 1), t.task("c", 2)])
  expect(t.peak).toBe(1)
})

test("each starts only after the previous one ends", async () => {
  const t = tracker()
  await runInOrder([t.task("a", 2), t.task("b", 1)])
  expect(t.log).toEqual(["start a", "end a", "start b", "end b"])
})

test("no tasks, no results", async () => {
  expect(await runInOrder([])).toEqual([])
})
