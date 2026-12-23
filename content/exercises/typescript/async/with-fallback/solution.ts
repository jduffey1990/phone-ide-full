export function withFallback(task: Promise<number>, fallback: number): Promise<number> {
  return task.catch(() => fallback);
}
