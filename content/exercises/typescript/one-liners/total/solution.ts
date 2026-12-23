export function total(nums: number[]): number {
  return nums.reduce((sum, n) => sum + n, 0);
}
