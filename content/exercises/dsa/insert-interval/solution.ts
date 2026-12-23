export function insert(
  intervals: number[][],
  newInterval: number[],
): number[][] {
  let [start, end] = newInterval;
  const result: number[][] = [];
  let i = 0;
  while (i < intervals.length && intervals[i][1] < start) {
    result.push(intervals[i]);
    i += 1;
  }
  while (i < intervals.length && intervals[i][0] <= end) {
    start = Math.min(start, intervals[i][0]);
    end = Math.max(end, intervals[i][1]);
    i += 1;
  }
  result.push([start, end]);
  result.push(...intervals.slice(i));
  return result;
}
