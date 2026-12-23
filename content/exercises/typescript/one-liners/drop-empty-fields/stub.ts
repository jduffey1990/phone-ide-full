export function compact(patch: Record<string, unknown>): Record<string, unknown> {
  return { ...patch }
}
