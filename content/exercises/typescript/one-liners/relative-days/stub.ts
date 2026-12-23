export function whenRelative(days: number): string {
  return new Intl.RelativeTimeFormat("en").format(days, "day")
}
