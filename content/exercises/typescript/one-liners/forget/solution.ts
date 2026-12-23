export function forget(cache: Map<string, number>, key: string): void {
  cache.delete(key);
}
