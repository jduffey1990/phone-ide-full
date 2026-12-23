const RANK = [
  "two",
  "three",
  "four",
  "five",
  "six",
  "seven",
  "eight",
  "nine",
  "ten",
  "jack",
  "queen",
  "king",
];

export function blackjackHighest(cards: string[]): string {
  let total = 0;
  let aces = 0;
  let highest = -1;

  for (const card of cards) {
    if (card === "ace") {
      aces += 1;
      total += 1;
      continue;
    }
    const rank = RANK.indexOf(card);
    total += Math.min(rank + 2, 10);
    highest = Math.max(highest, rank);
  }

  const aceIsEleven = aces > 0 && total + 10 <= 21;
  if (aceIsEleven) total += 10;

  const highCard = aceIsEleven || highest === -1 ? "ace" : RANK[highest];

  const result = total === 21 ? "blackjack" : total > 21 ? "above" : "below";
  return `${result} ${highCard}`;
}
