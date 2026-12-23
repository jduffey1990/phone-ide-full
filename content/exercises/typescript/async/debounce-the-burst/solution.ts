type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export function debounce<A extends unknown[]>(fn: (...args: A) => void, wait: number, timers: Timers): (...args: A) => void {
  let id: number | undefined
  return (...args) => {
    if (id !== undefined) timers.clearTimeout(id)
    id = timers.setTimeout(() => {
      id = undefined
      fn(...args)
    }, wait)
  }
}
