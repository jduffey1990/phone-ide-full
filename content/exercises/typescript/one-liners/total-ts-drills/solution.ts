export function total(scores: Record<string, number>): number {
  return Object.values(scores).reduce((sum, n) => sum + n, 0);
}
