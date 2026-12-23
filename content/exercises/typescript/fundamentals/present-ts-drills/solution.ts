export function present(items: (number | null | undefined)[]): number[] {
  return items.filter((item) => item != null);
}
