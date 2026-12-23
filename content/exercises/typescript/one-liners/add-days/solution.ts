export function addDays(date: Date, n: number): Date {
  return new Date(date.getTime() + n * 86_400_000);
}
