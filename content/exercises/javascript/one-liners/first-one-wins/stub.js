function uniqueBy(items, keyOf) {
  return [...new Map(items.map((x) => [keyOf(x), x])).values()]
}
