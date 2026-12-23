export function minWindow(s: string, t: string): string {
  const need = new Map<string, number>();
  for (let i = 0; i < t.length; i++) {
    need.set(t[i], (need.get(t[i]) ?? 0) + 1);
  }
  let missing = t.length;
  let left = 0;
  let bestStart = 0;
  let bestLength = Infinity;
  for (let right = 0; right < s.length; right++) {
    const entering = need.get(s[right]) ?? 0;
    if (entering > 0) missing -= 1;
    need.set(s[right], entering - 1);
    while (missing === 0) {
      if (right - left + 1 < bestLength) {
        bestStart = left;
        bestLength = right - left + 1;
      }
      const leaving = (need.get(s[left]) ?? 0) + 1;
      need.set(s[left], leaving);
      if (leaving > 0) missing += 1;
      left += 1;
    }
  }
  if (bestLength === Infinity) return "";
  return s.slice(bestStart, bestStart + bestLength);
}
