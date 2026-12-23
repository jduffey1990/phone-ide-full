// fn fails `failures` times (as a rejected promise), then succeeds.
function flaky(failures) {
  const f = async () => {
    f.calls++
    if (f.calls <= failures) throw new Error(`failure ${f.calls}`)
    return "ok"
  }
  f.calls = 0
  return f
}

function recordingSleep() {
  const waits = []
  const sleep = async (ms) => {
    waits.push(ms)
  }
  return { waits, sleep }
}

test("a first-try success does not wait", async () => {
  const { waits, sleep } = recordingSleep()
  expect(await retry(flaky(0), { attempts: 3, baseMs: 100, sleep })).toBe("ok")
  expect(waits).toEqual([])
})

test("succeeds on the third try after doubling waits", async () => {
  const { waits, sleep } = recordingSleep()
  expect(await retry(flaky(2), { attempts: 3, baseMs: 100, sleep })).toBe("ok")
  expect(waits).toEqual([100, 200])
})

test("gives up with the last error, with no wait after the last try", async () => {
  const { waits, sleep } = recordingSleep()
  const fn = flaky(5)
  await expect(retry(fn, { attempts: 3, baseMs: 50, sleep })).rejects.toThrow("failure 3")
  expect([fn.calls, waits]).toEqual([3, [50, 100]])
})
