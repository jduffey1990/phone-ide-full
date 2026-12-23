type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export function sleep(ms: number, signal: AbortSignal, timers: Timers): Promise<void> {
  return new Promise((resolve) => {
    timers.setTimeout(resolve, ms)
  })
}
