export function compress(s: string): string {
  const parts: string[] = [];
  let runStart = 0;
  for (let i = 1; i <= s.length; i++) {
    if (i === s.length || s[i] !== s[runStart]) {
      parts.push(s[runStart] + (i - runStart));
      runStart = i;
    }
  }
  const compressed = parts.join("");
  return compressed.length < s.length ? compressed : s;
}
