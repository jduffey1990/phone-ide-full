export function labelOf(labels: Record<string, string>, key: string): string {
  return labels[key] ?? "n/a";
}

export function countWord(counts: Record<string, number>, word: string): void {
  counts[word] = (counts[word] ?? 0) + 1;
}
