export function dateParts(text: string): Record<string, string> {
  return text.match(/(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})/)!.groups!;
}
