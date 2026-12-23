export function groupAnagrams(strs: string[]): string[][] {
  const groups = new Map<string, string[]>();
  for (const str of strs) {
    const key = [...str].sort().join("");
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key)!.push(str);
  }
  return [...groups.values()];
}
