export function longestBalanced(bits: number[]): number {
  const firstSeen = new Map<number, number>([[0, -1]]);
  let balance = 0;
  let best = 0;
  for (let i = 0; i < bits.length; i++) {
    balance += bits[i] === 1 ? 1 : -1;
    const first = firstSeen.get(balance);
    if (first === undefined) firstSeen.set(balance, i);
    else best = Math.max(best, i - first);
  }
  return best;
}
