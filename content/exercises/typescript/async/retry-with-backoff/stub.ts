export async function retry<T>(fn: () => Promise<T>, attempts: number, sleep: (ms: number) => Promise<void>): Promise<T> {
  return fn()
}
