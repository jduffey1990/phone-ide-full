export function remember(cache: Map<string, number>, key: string, value: number): void {
  cache.set(key, value);
}
