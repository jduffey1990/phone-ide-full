export function once<A extends unknown[], R>(fn: (...args: A) => R): (...args: A) => R {
  let result: R | undefined
  return (...args) => {
    if (result === undefined) result = fn(...args)
    return result as R
  }
}
