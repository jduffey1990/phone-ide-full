export function wordsIn(sentence: string): string[] {
  return sentence.split(/\s+/).filter(Boolean);
}
