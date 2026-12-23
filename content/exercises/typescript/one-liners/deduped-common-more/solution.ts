export function deduped(items: number[]): number[] {
  return [...new Set(items)];
}

export function common(a: number[], b: number[]): number[] {
  const lookup = new Set(b);
  return a.filter((x) => lookup.has(x));
}

export function union(a: Set<number>, b: Set<number>): Set<number> {
  return new Set([...a, ...b]);
}

export function hasDuplicates(items: number[]): boolean {
  return new Set(items).size !== items.length;
}
