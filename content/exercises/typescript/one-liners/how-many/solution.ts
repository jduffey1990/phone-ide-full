export function howMany(text: string, sub: string): number {
  return text.split(sub).length - 1;
}
