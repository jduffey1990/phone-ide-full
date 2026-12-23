function throttle(fn, ms, now = Date.now) {
  let lastRun = -Infinity
  return (...args) => {
    if (now() - lastRun < ms) return
    lastRun = now()
    fn(...args)
  }
}
