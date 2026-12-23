export function firstSuccess(tasks: Promise<string>[]): Promise<string> {
  return Promise.any(tasks);
}
