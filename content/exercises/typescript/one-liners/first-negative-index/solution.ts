export function firstNegativeIndex(nums: number[]): number {
  return nums.findIndex((n) => n < 0);
}
