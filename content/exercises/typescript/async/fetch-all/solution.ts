export function fetchAll(tasks: Promise<number>[]): Promise<number[]> {
  return Promise.all(tasks);
}
