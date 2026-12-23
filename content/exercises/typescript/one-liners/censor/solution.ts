export function censor(text: string, word: string): string {
  return text.replaceAll(word, "***");
}
