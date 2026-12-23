export async function doubled(task: Promise<number>): Promise<number> {
  return (await task) * 2;
}
