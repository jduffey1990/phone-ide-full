export function swap<T>(items: T[], i: number, j: number): T[] {
  ;[items[i], items[j]] = [items[j], items[i]]
  return items
}
