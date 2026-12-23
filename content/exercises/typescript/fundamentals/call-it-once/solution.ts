export function once<A extends unknown[], R>(fn: (...args: A) => R): (...args: A) => R {
  let called = false
  let result: R
  return (...args) => {
    if (!called) {
      called = true
      result = fn(...args)
    }
    return result
  }
}
