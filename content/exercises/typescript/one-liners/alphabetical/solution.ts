export function alphabetical(words: string[]): void {
  words.sort((a, b) => a.localeCompare(b));
}
