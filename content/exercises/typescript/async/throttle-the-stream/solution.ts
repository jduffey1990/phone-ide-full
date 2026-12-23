export function throttle<A extends unknown[]>(fn: (...args: A) => void, interval: number, now: () => number): (...args: A) => void {
  let lastRun = -Infinity
  return (...args) => {
    const t = now()
    if (t - lastRun < interval) return
    lastRun = t
    fn(...args)
  }
}
