export function ranked(names: string[]): string[] {
  return names.map((name, i) => `${i + 1}. ${name}`);
}

export function paired(names: string[], ages: number[]): [string, number][] {
  return names.map((name, i) => [name, ages[i]]);
}
