export function first<T>(list: T[]): T | undefined
export function first<T>(list: T[], n: number): T[]
export function first<T>(list: T[], n?: number): T | T[] | undefined {
  return list[0]
}
