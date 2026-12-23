export function toArray(value: string | string[]): string[] {
  return Array.isArray(value) ? value : [value];
}
