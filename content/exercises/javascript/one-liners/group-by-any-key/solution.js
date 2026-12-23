function groupBy(items, keyOf) {
  return items.reduce((groups, x) => ((groups[keyOf(x)] ??= []).push(x), groups), Object.create(null))
}
