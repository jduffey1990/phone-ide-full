function compare(x, y) {
  return x < y ? -1 : x > y ? 1 : 0
}

function sortBy(items, keys) {
  return [...items].sort((a, b) => compare(a[keys[0]], b[keys[0]]))
}
