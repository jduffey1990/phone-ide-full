export function hasFailedReading(readings: number[]): boolean {
  return readings.indexOf(NaN) !== -1
}
