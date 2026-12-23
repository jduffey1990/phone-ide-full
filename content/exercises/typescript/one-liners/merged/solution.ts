export function merged(a: Record<string, number>, b: Record<string, number>): Record<string, number> {
  return { ...a, ...b };
}
