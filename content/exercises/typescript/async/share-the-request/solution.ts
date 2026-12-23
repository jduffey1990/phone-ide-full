export function shareInFlight<T>(load: (key: string) => Promise<T>): (key: string) => Promise<T> {
  const inFlight = new Map<string, Promise<T>>()
  return (key) => {
    const existing = inFlight.get(key)
    if (existing) return existing
    const promise = load(key).finally(() => inFlight.delete(key))
    inFlight.set(key, promise)
    return promise
  }
}
