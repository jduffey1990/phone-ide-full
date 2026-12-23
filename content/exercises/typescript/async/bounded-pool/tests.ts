// fn(i) takes turns[i] event loop turns and returns i * 10. Tracks how many run at once.
function tracked(turns: number[]) {
  const log: string[] = []
  let running = 0
  let peak = 0
  const fn = async (i: number) => {
    running++
    peak = Math.max(peak, running)
    log.push(`start ${i}`)
    for (let k = 0; k < turns[i]; k++) await Promise.resolve()
    running--
    log.push(`end ${i}`)
    return i * 10
  }
  return { fn, log, peak: () => peak }
}

test("results come back in input order", async () => {
  const { fn } = tracked([3, 1, 2, 1])
  expect(await mapLimit([0, 1, 2, 3], 2, fn)).toEqual([0, 10, 20, 30])
})

test("never more than the limit at once", async () => {
  const { fn, peak } = tracked([2, 2, 2, 2, 2, 2])
  await mapLimit([0, 1, 2, 3, 4, 5], 2, fn)
  expect(peak()).toBe(2)
})

test("a free slot is refilled before the slow one finishes", async () => {
  const { fn, log } = tracked([8, 1, 1, 1])
  await mapLimit([0, 1, 2, 3], 2, fn)
  expect(log.indexOf("start 2") < log.indexOf("end 0")).toBe(true)
})

test("a limit bigger than the list is fine", async () => {
  const { fn, peak } = tracked([1, 1])
  expect(await mapLimit([0, 1], 5, fn)).toEqual([0, 10])
  expect(peak()).toBe(2)
})

test("an empty list resolves to an empty list", async () => {
  const { fn } = tracked([])
  expect(await mapLimit([], 3, fn)).toEqual([])
})
