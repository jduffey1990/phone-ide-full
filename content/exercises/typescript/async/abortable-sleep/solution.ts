type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export function sleep(ms: number, signal: AbortSignal, timers: Timers): Promise<void> {
  return new Promise((resolve, reject) => {
    if (signal.aborted) return reject(signal.reason)
    const onAbort = () => {
      timers.clearTimeout(id)
      reject(signal.reason)
    }
    const id = timers.setTimeout(() => {
      signal.removeEventListener("abort", onAbort)
      resolve()
    }, ms)
    signal.addEventListener("abort", onAbort, { once: true })
  })
}
