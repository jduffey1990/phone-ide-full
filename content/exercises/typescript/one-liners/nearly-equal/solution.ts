export function nearlyEqual(a: number, b: number): boolean {
  return Math.abs(a - b) < Number.EPSILON;
}
