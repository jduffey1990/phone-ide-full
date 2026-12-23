export function hasKey(obj: Record<string, unknown>, key: string): boolean {
  return key in obj;
}
