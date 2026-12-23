export function knows(cache: Map<string, number>, key: string): boolean {
  return cache.has(key);
}
