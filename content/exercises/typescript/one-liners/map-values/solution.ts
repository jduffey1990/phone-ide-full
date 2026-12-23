export function mapValues<V, W>(obj: Record<string, V>, fn: (value: V, key: string) => W): Record<string, W> {
  return Object.fromEntries(Object.entries(obj).map(([key, value]) => [key, fn(value, key)]))
}
