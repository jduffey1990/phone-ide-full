function makeCounter() {
  return {
    total: 0,
    add(n) {
      this.total += n
    },
  }
}

function countAll(items, counter) {
  items.forEach(counter.add)
  return counter.total
}
