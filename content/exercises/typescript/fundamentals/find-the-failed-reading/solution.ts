export function hasFailedReading(readings: number[]): boolean {
  return readings.includes(NaN)
}
