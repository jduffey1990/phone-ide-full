export function firstSettled(tasks: Promise<string>[]): Promise<string> {
  return Promise.race(tasks);
}
