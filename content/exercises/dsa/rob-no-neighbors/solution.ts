export function bestTake(values: number[]): number {
  let twoBack = 0;
  let oneBack = 0;
  for (const value of values) {
    [twoBack, oneBack] = [oneBack, Math.max(oneBack, twoBack + value)];
  }
  return oneBack;
}
