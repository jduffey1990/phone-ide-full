export async function inSequence(steps: (() => Promise<number>)[]): Promise<number[]> {
  const results: number[] = [];
  for (const step of steps) results.push(await step());
  return results;
}
