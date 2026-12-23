export function onlyStrings(items: unknown[]): string[] {
  return items.filter((item) => typeof item === "string");
}
