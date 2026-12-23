export function treeConstructor(pairs: string[]): boolean {
  const children = new Set<string>();
  const childCount = new Map<string, number>();
  for (const pair of pairs) {
    const [child, parent] = pair.slice(1, -1).split(",");
    if (children.has(child)) return false;
    children.add(child);
    const count = (childCount.get(parent) ?? 0) + 1;
    if (count > 2) return false;
    childCount.set(parent, count);
  }
  const roots = [...childCount.keys()].filter((p) => !children.has(p));
  return roots.length === 1;
}
