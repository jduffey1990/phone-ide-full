export function partition<T>(items: T[], test: (item: T) => boolean): [T[], T[]] {
  const pass: T[] = []
  const fail: T[] = []
  for (const item of items) (test(item) ? pass : fail).push(item)
  return [pass, fail]
}
