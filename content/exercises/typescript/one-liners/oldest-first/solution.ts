export function oldestFirst(dates: Date[]): Date[] {
  return dates.toSorted((a, b) => a.getTime() - b.getTime());
}
