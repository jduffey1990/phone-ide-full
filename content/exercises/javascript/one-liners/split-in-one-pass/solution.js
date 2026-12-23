function partition(items, test) {
  return items.reduce(([pass, fail], x) => (test(x) ? pass.push(x) : fail.push(x), [pass, fail]), [[], []])
}
