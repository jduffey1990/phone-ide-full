export function sumsTo(candidates: number[], target: number): number[][] {
  const nums = [...candidates].sort((a, b) => a - b);
  const result: number[][] = [];
  const path: number[] = [];

  function visit(start: number, remaining: number): void {
    if (remaining === 0) {
      result.push([...path]);
      return;
    }
    for (let i = start; i < nums.length; i++) {
      if (nums[i] > remaining) break;
      path.push(nums[i]);
      visit(i, remaining - nums[i]);
      path.pop();
    }
  }

  visit(0, target);
  return result;
}
