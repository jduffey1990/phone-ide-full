// A fake async fn: item n takes n trips through the microtask queue; records how many run at once.
function tracker() {
  const t = { running: 0, peak: 0, log: [] }
  t.fn = async (n) => {
    t.running++
    t.peak = Math.max(t.peak, t.running)
    t.log.push(`start ${n}`)
    for (let i = 0; i < n; i++) await null
    t.running--
    t.log.push(`end ${n}`)
    return n * 10
  }
  return t
}

test("results in item order, even when later items finish first", async () => {
  const t = tracker()
  expect(await mapLimit([5, 1, 3, 2, 4], 2, t.fn)).toEqual([50, 10, 30, 20, 40])
})

test("never more than the limit at once", async () => {
  const t = tracker()
  await mapLimit([3, 1, 2, 5, 4, 1], 2, t.fn)
  expect(t.peak).toBe(2)
})

test("actually uses the whole limit", async () => {
  const t = tracker()
  await mapLimit([2, 2, 2, 2, 2, 2], 3, t.fn)
  expect(t.peak).toBe(3)
})

test("a slow item does not hold back the rest", async () => {
  const t = tracker()
  await mapLimit([9, 1, 2, 3], 2, t.fn)
  const finishedBeforeSlowOne = t.log.slice(0, t.log.indexOf("end 9"))
  expect(finishedBeforeSlowOne).toContain("end 3")
})

test("a limit above the item count, and no items", async () => {
  const t = tracker()
  expect(await mapLimit([1], 10, t.fn)).toEqual([10])
  expect(await mapLimit([], 2, t.fn)).toEqual([])
})
