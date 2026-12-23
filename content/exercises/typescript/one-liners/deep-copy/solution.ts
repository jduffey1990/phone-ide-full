export function deepCopy(obj: { a: { b: number[] } }): { a: { b: number[] } } {
  return structuredClone(obj);
}
