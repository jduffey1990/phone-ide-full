export function joinUrl(base: string, path: string): string {
  return new URL(path, base).href;
}
