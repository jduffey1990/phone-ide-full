function makeLock() {
  return {
    held: false,
    acquire() {
      this.held = true
    },
    release() {
      this.held = false
    },
  }
}

test("returns what work returned, and releases", () => {
  const lock = makeLock()
  expect(withLock(lock, () => 42)).toBe(42)
  expect(lock.held).toBe(false)
})

test("work runs while the lock is held", () => {
  const lock = makeLock()
  expect(withLock(lock, () => lock.held)).toBe(true)
})

test("a throw still releases the lock", () => {
  const lock = makeLock()
  try {
    withLock(lock, () => {
      throw new Error("boom")
    })
  } catch {}
  expect(lock.held).toBe(false)
})

test("the error still reaches the caller", () => {
  const work = () => {
    throw new Error("boom")
  }
  expect(() => withLock(makeLock(), work)).toThrow("boom")
})
