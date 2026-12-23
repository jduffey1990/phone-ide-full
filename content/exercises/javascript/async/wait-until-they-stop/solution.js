function debounce(fn, ms, timers = globalThis) {
  let pending
  return (...args) => {
    timers.clearTimeout(pending)
    pending = timers.setTimeout(() => fn(...args), ms)
  }
}
