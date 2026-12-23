export function shareInFlight<T>(load: (key: string) => Promise<T>): (key: string) => Promise<T> {
  return (key) => load(key)
}
