export function firstBig(nums: number[], limit: number): number | undefined {
  return nums.find((n) => n > limit);
}
