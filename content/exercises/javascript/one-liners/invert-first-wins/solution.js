function invert(obj) {
  return Object.fromEntries(Object.entries(obj).reverse().map(([k, v]) => [v, k]))
}
