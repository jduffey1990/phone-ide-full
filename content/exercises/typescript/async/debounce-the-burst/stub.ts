type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export function debounce<A extends unknown[]>(fn: (...args: A) => void, wait: number, timers: Timers): (...args: A) => void {
  return (...args) => fn(...args)
}
