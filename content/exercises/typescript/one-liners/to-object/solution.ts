export function toObject(map: Map<string, number>): Record<string, number> {
  return Object.fromEntries(map);
}
