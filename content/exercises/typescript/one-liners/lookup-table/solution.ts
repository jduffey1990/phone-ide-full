export function lookupTable(keys: string[], values: number[]): Record<string, number> {
  return Object.fromEntries(keys.map((key, i) => [key, values[i]]));
}
