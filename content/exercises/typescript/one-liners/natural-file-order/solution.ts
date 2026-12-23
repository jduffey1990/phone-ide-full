export function naturalOrder(names: string[]): string[] {
  return [...names].sort(new Intl.Collator("en", { numeric: true, sensitivity: "base" }).compare)
}
