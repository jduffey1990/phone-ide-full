export function lastFour(card: string): string {
  return card.slice(-4);
}

export function withoutEnds(text: string): string {
  return text.slice(1, -1);
}
