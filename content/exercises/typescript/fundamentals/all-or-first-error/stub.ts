type Result<T> = { ok: true; value: T } | { ok: false; error: string }

export function all<T>(results: Result<T>[]): Result<T[]> {
  return { ok: true, value: [] }
}
