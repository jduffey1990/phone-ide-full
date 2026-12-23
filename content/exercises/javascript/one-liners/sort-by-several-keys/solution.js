function compare(x, y) {
  return x < y ? -1 : x > y ? 1 : 0
}

function sortBy(items, keys) {
  return [...items].sort((a, b) => keys.reduce((order, k) => order || compare(a[k], b[k]), 0))
}
