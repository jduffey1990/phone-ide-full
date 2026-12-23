export function makeGetters(n: number): Array<() => number> {
  const getters: Array<() => number> = []
  for (let i = 0; i < n; i++) getters.push(() => i)
  return getters
}
