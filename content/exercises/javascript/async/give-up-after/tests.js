const never = () => new Promise(() => {})
const now = () => Promise.resolve()

// Work that finishes, but only after several trips through the microtask queue.
async function slowWork() {
  for (let i = 0; i < 5; i++) await null
  return "late"
}

test("the work wins: its value comes through", async () => {
  expect(await withTimeout(Promise.resolve("done"), 50, never)).toBe("done")
})

test("the work fails first: its own error comes through", async () => {
  await expect(withTimeout(Promise.reject(new Error("boom")), 50, never)).rejects.toThrow("boom")
})

test("the timer wins: a timeout error", async () => {
  await expect(withTimeout(slowWork(), 50, now)).rejects.toThrow("timed out after 50ms")
})

test("waits the number of ms it was given", async () => {
  const asked = []
  await withTimeout(Promise.resolve(1), 250, (ms) => (asked.push(ms), never()))
  expect(asked).toEqual([250])
})
