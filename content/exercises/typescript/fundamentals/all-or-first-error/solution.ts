type Result<T> = { ok: true; value: T } | { ok: false; error: string }

export function all<T>(results: Result<T>[]): Result<T[]> {
  const values: T[] = []
  for (const result of results) {
    if (!result.ok) return result
    values.push(result.value)
  }
  return { ok: true, value: values }
}
