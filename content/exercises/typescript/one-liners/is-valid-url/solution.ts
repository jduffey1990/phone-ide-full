export function isValidUrl(text: string): boolean {
  return URL.canParse(text);
}
