export function countWord(text: string, word: string): number {
  return (text.match(new RegExp(word, "gi")) ?? []).length;
}
