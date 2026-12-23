export function makeGetters(n: number): Array<() => number> {
  const getters: Array<() => number> = []
  for (var i = 0; i < n; i++) getters.push(() => i)
  return getters
}
