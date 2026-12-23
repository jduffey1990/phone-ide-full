export function replacedAt(items: number[], i: number, value: number): number[] {
  return items.with(i, value);
}
