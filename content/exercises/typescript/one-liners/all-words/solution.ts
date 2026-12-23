export function allWords(sentences: string[]): string[] {
  return sentences.flatMap((sentence) => sentence.split(" "));
}
