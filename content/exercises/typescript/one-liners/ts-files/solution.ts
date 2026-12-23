export function tsFiles(names: string[]): string[] {
  return names.filter((name) => name.endsWith(".ts"));
}
