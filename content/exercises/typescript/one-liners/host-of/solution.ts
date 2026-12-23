export function hostOf(url: string): string {
  return new URL(url).hostname;
}
