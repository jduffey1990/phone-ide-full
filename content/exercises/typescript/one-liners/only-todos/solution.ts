export function onlyTodos(lines: string[]): string[] {
  return lines.filter((line) => line.startsWith("TODO"));
}
