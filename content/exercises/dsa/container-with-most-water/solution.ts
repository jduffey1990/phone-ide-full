export function maxArea(height: number[]): number {
  let left = 0;
  let right = height.length - 1;
  let best = 0;
  while (left < right) {
    const shorter = Math.min(height[left], height[right]);
    best = Math.max(best, shorter * (right - left));
    if (height[left] <= height[right]) left += 1;
    else right -= 1;
  }
  return best;
}
