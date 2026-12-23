export function isoString(date: Date): string {
  return date.toISOString();
}

export function dayOnly(date: Date): string {
  return date.toISOString().slice(0, 10);
}
