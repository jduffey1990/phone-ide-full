export function take<T>(items: Iterable<T>, n: number): T[] {
  const out: T[] = []
  if (n <= 0) return out
  for (const item of items) {
    out.push(item)
    if (out.length === n) break
  }
  return out
}
