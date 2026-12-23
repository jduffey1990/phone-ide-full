type Change = { id: string; value: string };

export function coalesce(changes: Change[]): Change[] {
  return [...new Map(changes.map((c) => [c.id, c])).values()];
}
