function debounce(fn, ms, timers = globalThis) {
  return (...args) => fn(...args)
}
