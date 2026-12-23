function pipe(...fns) {
  return (x) => fns.reduce((value, f) => f(value), x)
}
