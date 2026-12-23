export function evensBelow(n: number): number[] {
  return Array.from({ length: Math.ceil(n / 2) }, (_, i) => i * 2);
}

export function countdown(n: number): number[] {
  return Array.from({ length: n }, (_, i) => n - i);
}
