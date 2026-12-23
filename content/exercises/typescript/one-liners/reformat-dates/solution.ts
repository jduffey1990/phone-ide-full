export function usDates(text: string): string {
  return text.replace(/(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})/g, "$<m>/$<d>/$<y>")
}
