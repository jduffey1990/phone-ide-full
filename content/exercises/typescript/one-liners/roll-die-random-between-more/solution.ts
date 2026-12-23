export function rollDie(): number {
  return Math.floor(Math.random() * 6) + 1;
}

export function randomBetween(lo: number, hi: number): number {
  return Math.floor(Math.random() * (hi - lo + 1)) + lo;
}

export function pick(items: string[]): string {
  return items[Math.floor(Math.random() * items.length)];
}
