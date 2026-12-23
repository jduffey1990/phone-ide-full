export function unmark(visited: Set<string>, id: string): void {
  visited.delete(id);
}
