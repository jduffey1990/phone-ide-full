export function deepFreeze<T>(obj: T): T {
  return Object.freeze(obj)
}
