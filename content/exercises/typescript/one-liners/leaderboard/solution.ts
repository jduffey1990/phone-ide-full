export function leaderboard(scores: Record<string, number>): string[] {
  return Object.entries(scores).sort(([, a], [, b]) => b - a).map(([name]) => name);
}
