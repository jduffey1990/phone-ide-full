export function allNumbers(text: string): string[] {
  return text.match(/\d+/g) ?? [];
}

export function areaCode(phone: string): string | undefined {
  return phone.match(/\((\d{3})\)/)?.[1];
}
