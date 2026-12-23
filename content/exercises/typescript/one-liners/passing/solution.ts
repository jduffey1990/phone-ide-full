export function passing(scores: Record<string, number>, cutoff: number): string[] {
  return Object.entries(scores).filter(([, score]) => score >= cutoff).map(([name]) => name);
}
