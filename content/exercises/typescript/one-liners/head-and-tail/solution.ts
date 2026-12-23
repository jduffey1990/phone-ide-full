export function headAndTail(items: number[]): [number | undefined, number[]] {
  const [head, ...tail] = items;
  return [head, tail];
}
