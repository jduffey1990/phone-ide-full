export function numbered(items: string[]): [number, string][] {
  return [...items.entries()];
}
