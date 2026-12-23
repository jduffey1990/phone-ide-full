export function blankScorecard(players: string[]): Record<string, number> {
  return Object.fromEntries(players.map((player) => [player, 0]));
}
