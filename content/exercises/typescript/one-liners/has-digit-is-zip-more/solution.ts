export function hasDigit(text: string): boolean {
  return /\d/.test(text);
}

export function isZip(text: string): boolean {
  return /^\d{5}$/.test(text);
}

export function isHexColor(text: string): boolean {
  return /^#[0-9a-f]{6}$/i.test(text);
}
