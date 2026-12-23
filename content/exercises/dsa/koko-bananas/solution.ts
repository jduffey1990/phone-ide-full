export function minEatingSpeed(piles: number[], h: number): number {
  const finishesAt = (speed: number) => {
    let hours = 0;
    for (const pile of piles) hours += Math.ceil(pile / speed);
    return hours <= h;
  };

  let lo = 1;
  let hi = 1;
  for (const pile of piles) hi = Math.max(hi, pile);
  while (lo < hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (finishesAt(mid)) hi = mid;
    else lo = mid + 1;
  }
  return lo;
}
