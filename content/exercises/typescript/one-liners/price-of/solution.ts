export function priceOf(prices: Record<string, number>, item: string): number | undefined {
  return prices[item];
}
