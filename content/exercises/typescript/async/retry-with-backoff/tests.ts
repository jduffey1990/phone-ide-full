// fn fails `failures` times (error 'fail 1', 'fail 2', ...) and then returns 'ok'.
function flaky(failures: number) {
  let calls = 0
  const fn = async () => {
    calls++
    if (calls <= failures) throw new Error(`fail ${calls}`)
    return "ok"
  }
  return { fn, calls: () => calls }
}

function recordSleeps() {
  const waits: number[] = []
  return { sleep: async (ms: number) => void waits.push(ms), waits }
}

test("first try works: one call, no waiting", async () => {
  const { fn, calls } = flaky(0)
  const { sleep, waits } = recordSleeps()
  expect(await retry(fn, 3, sleep)).toBe("ok")
  expect([calls(), waits.length]).toEqual([1, 0])
})

test("fails twice then works, waiting 100 then 200", async () => {
  const { fn } = flaky(2)
  const { sleep, waits } = recordSleeps()
  expect(await retry(fn, 3, sleep)).toBe("ok")
  expect(waits).toEqual([100, 200])
})

test("gives up after the last attempt with the last error", async () => {
  const { fn, calls } = flaky(10)
  const { sleep } = recordSleeps()
  await expect(retry(fn, 3, sleep)).rejects.toThrow("fail 3")
  expect(calls()).toBe(3)
})

test("no wait after the final failure", async () => {
  const { fn } = flaky(10)
  const { sleep, waits } = recordSleeps()
  await retry(fn, 4, sleep).catch(() => {})
  expect(waits).toEqual([100, 200, 400])
})
