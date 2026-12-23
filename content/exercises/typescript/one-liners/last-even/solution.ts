export function lastEven(nums: number[]): number | undefined {
  return nums.findLast((n) => n % 2 === 0);
}
