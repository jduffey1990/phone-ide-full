export function pivotIndex(nums: number[]): number {
  let total = 0;
  for (const num of nums) total += num;
  let left = 0;
  for (let i = 0; i < nums.length; i++) {
    if (total - left - nums[i] === left) return i;
    left += nums[i];
  }
  return -1;
}
