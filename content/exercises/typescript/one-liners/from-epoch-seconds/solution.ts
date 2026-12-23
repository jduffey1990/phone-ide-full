export function fromEpochSeconds(seconds: number): Date {
  return new Date(seconds * 1000);
}
