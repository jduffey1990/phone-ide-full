export function bucket(groups: Map<string, string[]>, key: string): string[] {
  if (!groups.has(key)) groups.set(key, []);
  return groups.get(key)!;
}
