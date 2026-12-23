function partition(items, test) {
  return [items.filter(test), items.filter((x) => !test(x))]
}
