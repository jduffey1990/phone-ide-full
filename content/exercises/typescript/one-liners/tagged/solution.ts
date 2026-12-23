export function tagged(key: string, value: number): Record<string, number> {
  return { [key]: value };
}
