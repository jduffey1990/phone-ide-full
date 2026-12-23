function withTimeout(promise, ms, delay) {
  const timeout = delay(ms).then(() => {
    throw new Error(`timed out after ${ms}ms`)
  })
  return Promise.race([promise, timeout])
}
