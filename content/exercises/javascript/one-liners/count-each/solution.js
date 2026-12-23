function countEach(items) {
  return items.reduce((counts, x) => counts.set(x, (counts.get(x) ?? 0) + 1), new Map())
}
