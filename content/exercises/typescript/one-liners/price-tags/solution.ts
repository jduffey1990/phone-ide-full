export function priceTags(prices: number[]): string[] {
  return prices.map((price) => price.toFixed(2));
}
