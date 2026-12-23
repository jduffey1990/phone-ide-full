export function daysBetween(a: Date, b: Date): number {
  return (b.getTime() - a.getTime()) / 86_400_000;
}

export function sameMoment(a: Date, b: Date): boolean {
  return a.getTime() === b.getTime();
}
