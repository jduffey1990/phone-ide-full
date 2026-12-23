const DIGITS = /^\d+$/g

export function isNumericId(id: string): boolean {
  return DIGITS.test(id)
}
