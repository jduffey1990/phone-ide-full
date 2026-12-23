export function shortCount(n: number): string {
  return new Intl.NumberFormat("en-US", { notation: "compact" }).format(n)
}
