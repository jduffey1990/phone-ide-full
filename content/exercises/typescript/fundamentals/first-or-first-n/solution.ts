export function first<T>(list: T[]): T | undefined
export function first<T>(list: T[], n: number): T[]
export function first<T>(list: T[], n?: number): T | T[] | undefined {
  return n === undefined ? list[0] : list.slice(0, n)
}
