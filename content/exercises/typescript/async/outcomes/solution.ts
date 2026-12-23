export async function outcomes(tasks: Promise<number>[]): Promise<string[]> {
  return (await Promise.allSettled(tasks)).map((result) => result.status);
}
