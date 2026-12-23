export function inWords(names: string[]): string {
  return new Intl.ListFormat("en-US", { type: "conjunction" }).format(names)
}
