export function fromObject(obj: Record<string, number>): Map<string, number> {
  return new Map(Object.entries(obj));
}
