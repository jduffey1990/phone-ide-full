export function topWord(counts: Map<string, number>): string {
  return [...counts].sort((a, b) => b[1] - a[1])[0][0];
}
