export function weekdayIndex(date: Date): number {
  return date.getUTCDay();
}

export function isWeekend(date: Date): boolean {
  return [0, 6].includes(date.getUTCDay());
}
