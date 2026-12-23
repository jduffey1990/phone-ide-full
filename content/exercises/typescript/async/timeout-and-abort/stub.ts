type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export function withTimeout<T>(task: (signal: AbortSignal) => Promise<T>, ms: number, timers: Timers): Promise<T> {
  const timeout = new Promise<never>((_, reject) => {
    timers.setTimeout(() => reject(new Error(`timed out after ${ms}ms`)), ms)
  })
  return Promise.race([task(new AbortController().signal), timeout])
}
