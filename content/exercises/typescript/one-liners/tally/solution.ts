export function tally(items: number[], value: number): number {
  return items.filter((item) => item === value).length;
}
