export function throttle<A extends unknown[]>(fn: (...args: A) => void, interval: number, now: () => number): (...args: A) => void {
  return fn
}
