function debounce(fn, ms, timers) {
  let timer = null
  return (...args) => {
    timers.clearTimeout(timer)
    timer = timers.setTimeout(() => fn(...args), ms)
  }
}
