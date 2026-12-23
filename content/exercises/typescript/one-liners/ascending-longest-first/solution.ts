export function ascending(nums: number[]): void {
  nums.sort((a, b) => a - b);
}

export function longestFirst(words: string[]): void {
  words.sort((a, b) => b.length - a.length);
}
