export function seen(visited: Set<string>, id: string): boolean {
  return visited.has(id);
}
