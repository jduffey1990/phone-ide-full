export function toCents(prices: number[]): number[] {
  return prices.map((price) => Math.round(price * 100) / 100);
}
