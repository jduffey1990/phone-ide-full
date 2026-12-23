export function longestConsecutive(nums: number[]): number {
  const present = new Set(nums);
  let best = 0;
  for (const num of present) {
    if (present.has(num - 1)) continue;
    let length = 1;
    while (present.has(num + length)) length += 1;
    best = Math.max(best, length);
  }
  return best;
}
