export function isValid(s: string): boolean {
  const closes: Record<string, string> = { ")": "(", "]": "[", "}": "{" };
  const stack: string[] = [];
  for (const ch of s) {
    if (ch in closes) {
      if (stack.pop() !== closes[ch]) return false;
    } else {
      stack.push(ch);
    }
  }
  return stack.length === 0;
}
