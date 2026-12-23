export function maxSubarray(nums: number[]): number {
  let best = nums[0];
  let current = nums[0];
  for (const num of nums.slice(1)) {
    current = Math.max(num, current + num);
    best = Math.max(best, current);
  }
  return best;
}
