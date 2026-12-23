function makeCounter() {
  return {
    total: 0,
    add(n) {
      this.total += n
    },
  }
}

function countAll(items, counter) {
  items.forEach((n) => counter.add(n))
  return counter.total
}
