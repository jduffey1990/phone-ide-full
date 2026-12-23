type Timers = { setTimeout(fn: () => void, ms: number): number; clearTimeout(id: number): void }

export async function withTimeout<T>(task: (signal: AbortSignal) => Promise<T>, ms: number, timers: Timers): Promise<T> {
  const controller = new AbortController()
  let id = 0
  const timeout = new Promise<never>((_, reject) => {
    id = timers.setTimeout(() => {
      controller.abort()
      reject(new Error(`timed out after ${ms}ms`))
    }, ms)
  })
  try {
    return await Promise.race([task(controller.signal), timeout])
  } finally {
    timers.clearTimeout(id)
  }
}
