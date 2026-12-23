const DIGITS = /^\d+$/

export function isNumericId(id: string): boolean {
  return DIGITS.test(id)
}
