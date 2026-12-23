export function comesBefore(a: string, b: string): boolean {
  return a.localeCompare(b) < 0;
}
