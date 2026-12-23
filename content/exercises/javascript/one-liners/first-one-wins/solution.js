function uniqueBy(items, keyOf) {
  const seen = new Set()
  return items.filter((x) => !seen.has(keyOf(x)) && seen.add(keyOf(x)))
}
