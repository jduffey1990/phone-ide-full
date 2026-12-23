export function minutesAndSeconds(totalSeconds: number): [number, number] {
  return [Math.floor(totalSeconds / 60), totalSeconds % 60];
}
