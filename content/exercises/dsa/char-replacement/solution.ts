export function characterReplacement(s: string, k: number): number {
  const counts = new Map<string, number>();
  let mostSeen = 0;
  let left = 0;
  let best = 0;
  for (let right = 0; right < s.length; right++) {
    const count = (counts.get(s[right]) ?? 0) + 1;
    counts.set(s[right], count);
    mostSeen = Math.max(mostSeen, count);
    if (right - left + 1 - mostSeen > k) {
      counts.set(s[left], (counts.get(s[left]) ?? 0) - 1);
      left += 1;
    }
    best = Math.max(best, right - left + 1);
  }
  return best;
}
