export function recall(cache: Map<string, number>, key: string): number | undefined {
  return cache.get(key);
}

export function recallOr(cache: Map<string, number>, key: string, fallback: number): number {
  return cache.get(key) ?? fallback;
}
