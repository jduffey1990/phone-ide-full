export function pipe<T>(fns: Array<(value: T) => T>): (input: T) => T {
  return (input) => fns.reduce((value, fn) => fn(value), input)
}
