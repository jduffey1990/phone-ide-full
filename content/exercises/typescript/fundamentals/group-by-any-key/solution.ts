export function groupBy<T>(items: T[], key: (item: T) => string): Record<string, T[]> {
  const groups: Record<string, T[]> = Object.create(null)
  for (const item of items) (groups[key(item)] ??= []).push(item)
  return groups
}
