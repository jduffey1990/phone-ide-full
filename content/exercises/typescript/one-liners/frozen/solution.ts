export function frozen(config: Record<string, number>): Readonly<Record<string, number>> {
  return Object.freeze(config);
}
