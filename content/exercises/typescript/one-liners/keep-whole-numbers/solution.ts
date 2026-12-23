export function wholeNumbers(inputs: string[]): number[] {
  return inputs.flatMap((s) => (/^\d+$/.test(s) ? [Number(s)] : []))
}
