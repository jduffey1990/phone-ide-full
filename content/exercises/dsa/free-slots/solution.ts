type Slot = [start: number, end: number];

export function freeSlots(
  busy: Slot[],
  dayStart: number,
  dayEnd: number,
): Slot[] {
  const free: Slot[] = [];
  let cursor = dayStart;
  for (const [start, end] of [...busy].sort((a, b) => a[0] - b[0])) {
    if (start >= dayEnd) break;
    if (start > cursor) free.push([cursor, start]);
    cursor = Math.max(cursor, end);
  }
  if (cursor < dayEnd) free.push([cursor, dayEnd]);
  return free;
}
