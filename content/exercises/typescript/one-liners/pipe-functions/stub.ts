export function pipe<T>(fns: Array<(value: T) => T>): (input: T) => T {
  return (input) => input
}
