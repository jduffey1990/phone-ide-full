export function keyAndValue(line: string): [string, string] {
  return [line.slice(0, line.indexOf("=")), line.slice(line.indexOf("=") + 1)];
}
