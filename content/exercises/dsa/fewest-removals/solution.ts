export function fewestRemovals(intervals: number[][]): number {
  let kept = 0;
  let lastEnd = -Infinity;
  for (const [start, end] of [...intervals].sort((a, b) => a[1] - b[1])) {
    if (start >= lastEnd) {
      kept += 1;
      lastEnd = end;
    }
  }
  return intervals.length - kept;
}
