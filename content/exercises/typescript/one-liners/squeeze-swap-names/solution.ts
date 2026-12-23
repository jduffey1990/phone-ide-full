export function squeeze(text: string): string {
  return text.replace(/\s+/g, " ");
}

export function swapNames(name: string): string {
  return name.replace(/(\w+), (\w+)/, "$2 $1");
}
