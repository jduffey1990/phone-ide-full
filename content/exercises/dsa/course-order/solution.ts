export function courseOrder(n: number, prereqs: number[][]): number[] {
  const unlocks: number[][] = Array.from({ length: n }, () => []);
  const waitingOn = new Array(n).fill(0);
  for (const [course, needs] of prereqs) {
    unlocks[needs].push(course);
    waitingOn[course]++;
  }

  const order: number[] = [];
  for (let c = 0; c < n; c++) {
    if (waitingOn[c] === 0) order.push(c);
  }
  for (let i = 0; i < order.length; i++) {
    for (const next of unlocks[order[i]]) {
      waitingOn[next]--;
      if (waitingOn[next] === 0) order.push(next);
    }
  }
  return order.length === n ? order : [];
}
